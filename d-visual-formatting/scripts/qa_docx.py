#!/usr/bin/env python3
"""Read-only DOCX quality audit for the D-visual-formatting skill.

Usage:
    python scripts/qa_docx.py final.docx --source original.docx --json report.json --strict

Reports body/table font sizes, document structure, known embedded objects and
potential missing original numbers, references and URLs. It does not prove that
paraphrased claims preserve semantic meaning. Review the fidelity ledger too.
"""

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import zipfile
from xml.etree import ElementTree

from docx import Document
from docx.oxml.ns import qn


TOKEN_PATTERNS = {
    "percentages": re.compile(r"(?<!\w)[+-]?\d+(?:\.\d+)?\s*%"),
    "decimals": re.compile(r"(?<![\w.])[+-]?\d+\.\d+(?![\w.])"),
    "dates": re.compile(r"\b(?:\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{1,2}[-/.]\d{1,2}[-/.]\d{4})\b"),
    "numeric_literals": re.compile(r"(?<![A-Za-z0-9])\d{2,}(?:,\d{3})*(?![A-Za-z0-9])"),
    "citation_keys": re.compile(r"\[(?:[A-Z]{1,4}\d+[a-z]?|\d+(?:\s*[-,]\s*\d+)*)\]"),
    "urls": re.compile(r"https?://[^\s<>\]\)\"']+"),
    "dois": re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.IGNORECASE),
}


def get_style_size(style):
    """Walk character/paragraph style inheritance for a point size."""
    seen = set()
    while style is not None and getattr(style, "style_id", None) not in seen:
        seen.add(getattr(style, "style_id", None))
        if getattr(style, "font", None) is not None and style.font.size:
            return round(style.font.size.pt, 2)
        style = getattr(style, "base_style", None)
    return None


def default_doc_size(doc):
    try:
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        # python-docx supports XPath on its OxmlElements, but local-name XML is robust.
        xml = ElementTree.fromstring(doc.styles.element.xml)
        for e in xml.findall(".//w:docDefaults/w:rPrDefault/w:rPr/w:sz", ns):
            val = e.get(qn("w:val"))
            if val:
                return round(int(val) / 2.0, 2)
    except (ElementTree.ParseError, TypeError, ValueError):
        return None
    return None


def effective_run_size(doc, p, run):
    if run.font.size:
        return round(run.font.size.pt, 2), "run"
    character_size = get_style_size(getattr(run, "style", None))
    if character_size:
        return character_size, "character_style"
    para_size = get_style_size(p.style)
    if para_size:
        return para_size, "paragraph_style"
    normal_style = next((style for style in doc.styles
                         if (style.name or "").casefold() == "normal"), None)
    normal_size = get_style_size(normal_style)
    if normal_size:
        return normal_size, "normal_style"
    fallback = default_doc_size(doc)
    if fallback:
        return fallback, "doc_defaults"
    return None, "unresolved"


def is_heading(p):
    name = (p.style.name or "").lower() if p.style else ""
    return name.startswith("heading") or name in {
        "title", "subtitle", "toc heading", "appendix title", "document title"
    }


def walk_table(table, path="table"):
    for ridx, row in enumerate(table.rows, 1):
        for cidx, cell in enumerate(row.cells, 1):
            prefix = f"{path}/r{ridx}c{cidx}"
            for pidx, p in enumerate(cell.paragraphs, 1):
                yield p, f"{prefix}/p{pidx}", True
            for ntidx, nt in enumerate(cell.tables, 1):
                yield from walk_table(nt, f"{prefix}/nested{ntidx}")


def paragraphs_and_context(doc):
    for i, p in enumerate(doc.paragraphs, 1):
        yield p, f"body/p{i}", False
    for tidx, table in enumerate(doc.tables, 1):
        yield from walk_table(table, f"table{tidx}")


def all_doc_text(doc):
    return "\n".join(p.text for p, _, _ in paragraphs_and_context(doc))


def relationship_and_media_report(filename):
    report = {"external_link_targets": [], "media_files": 0,
              "embedded_parts": [], "has_footnotes": False,
              "has_endnotes": False, "has_comments": False}
    with zipfile.ZipFile(filename) as z:
        names = z.namelist()
        report["media_files"] = sum(1 for n in names if n.startswith("word/media/") and not n.endswith("/"))
        report["embedded_parts"] = sorted(n for n in names if n.startswith("word/embeddings/") and not n.endswith("/"))[:30]
        for part in ("footnotes", "endnotes", "comments"):
            report[f"has_{part}"] = f"word/{part}.xml" in names
        for rel_file in names:
            if not rel_file.startswith("word/_rels/") or not rel_file.endswith(".rels"):
                continue
            root = ElementTree.fromstring(z.read(rel_file))
            for rel in root:
                if rel.attrib.get("TargetMode") == "External":
                    target = rel.attrib.get("Target", "")
                    if target:
                        report["external_link_targets"].append(target)
    report["external_link_targets"] = sorted(set(report["external_link_targets"]))
    return report


def first_header_repeats(table):
    try:
        first_row = table.rows[0]
        trpr = first_row._tr.trPr
        if trpr is None:
            return False
        for item in trpr:
            if item.tag == qn("w:tblHeader"):
                return item.get(qn("w:val"), "1") not in ("0", "false", "off")
    except (AttributeError, IndexError):
        pass
    return False


def inspect_docx(filename, target_pt):
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(path)
    doc = Document(path)
    paragraphs = list(paragraphs_and_context(doc))
    violations = []
    unresolved = []
    sizes = Counter()
    headings = Counter()
    checked_runs = 0
    for p, location, in_table in paragraphs:
        if is_heading(p) and not in_table:
            headings[p.style.name] += 1
        if is_heading(p) and not in_table:
            continue  # Titles and semantic headings may use larger fonts.
        for run in p.runs:
            if not run.text.strip():
                continue
            checked_runs += 1
            pt, inherited_from = effective_run_size(doc, p, run)
            preview = run.text.strip().replace("\n", " ")[:88]
            if pt is None:
                unresolved.append({"where": location, "text": preview,
                                   "paragraph_style": p.style.name if p.style else "?"})
                continue
            sizes[str(pt)] += 1
            if abs(pt - target_pt) > 0.04:
                violations.append({"where": location, "text": preview,
                                   "size_pt": pt, "source": inherited_from,
                                   "table_text": in_table,
                                   "paragraph_style": p.style.name if p.style else "?"})
    tables = []
    table_width_alerts = []
    for i, table in enumerate(doc.tables, 1):
        try:
            width = [round(cell.width.inches, 2) if cell.width else None
                     for cell in table.rows[0].cells]
        except IndexError:
            width = []
        # Advisory flag when tiny marker values receive essentially the same
        # width as much longer prose. Cell contents and page context still
        # require human judgment before resizing.
        if len(width) > 1 and all(w is not None and w > 0 for w in width):
            analysis_rows = list(table.rows[1:]) if len(table.rows) > 1 else list(table.rows)
            avg_chars = []
            for c in range(len(width)):
                values = [len(row.cells[c].text.strip()) for row in analysis_rows]
                avg_chars.append(round(sum(values) / len(values), 1) if values else 0.0)
            width_total = sum(width)
            shares = [w / width_total for w in width]
            short = min(range(len(width)), key=lambda j: avg_chars[j])
            long = max(range(len(width)), key=lambda j: avg_chars[j])
            if (short != long and avg_chars[short] <= 10 and avg_chars[long] >= 25
                    and avg_chars[long] >= 3.5 * max(1, avg_chars[short])
                    and shares[short] >= shares[long] * 0.78):
                table_width_alerts.append({
                    "table": i, "short_column_1_based": short + 1,
                    "long_column_1_based": long + 1,
                    "short_column_avg_characters": avg_chars[short],
                    "long_column_avg_characters": avg_chars[long],
                    "short_column_width_share": round(shares[short], 3),
                    "long_column_width_share": round(shares[long], 3),
                    "review": "Consider shrinking short-value column and widening prose column."
                })
        tables.append({"index": i, "rows": len(table.rows),
                       "columns": len(table.columns),
                       "first_row_repeats": first_header_repeats(table),
                       "first_row_cell_widths_in": width})
    media = relationship_and_media_report(filename)
    return {
        "file": str(path.resolve()),
        "paragraphs": len(doc.paragraphs), "paragraphs_with_cells": len(paragraphs),
        "headings": dict(headings), "tables": tables,
        "table_width_alerts": table_width_alerts,
        "inline_shapes": len(doc.inline_shapes),
        "embedded_assets": media,
        "checked_nonempty_runs": checked_runs,
        "effective_sizes_pt": dict(sorted(sizes.items(), key=lambda x: float(x[0]))),
        "target_pt": target_pt,
        "size_violations_count": len(violations), "size_violations": violations[:500],
        "unresolved_font_sizes_count": len(unresolved), "unresolved_font_sizes": unresolved[:500],
        "_doc_text": all_doc_text(doc),
    }


def compare_source(source_report, revised_report):
    source_text, final_text = source_report["_doc_text"], revised_report["_doc_text"]
    comparison = {}
    for label, regexp in TOKEN_PATTERNS.items():
        before = set(m.group(0).strip() for m in regexp.finditer(source_text))
        after = set(m.group(0).strip() for m in regexp.finditer(final_text))
        comparison[label] = {
            "source_unique": len(before), "revised_unique": len(after),
            "missing_exact_literals": sorted(before - after, key=str.casefold)[:100],
            "new_exact_literals": sorted(after - before, key=str.casefold)[:100],
        }
    original_assets = source_report["embedded_assets"]
    changed_assets = revised_report["embedded_assets"]
    comparison["embedded_content_review"] = {
        "footnotes_lost": original_assets["has_footnotes"] and not changed_assets["has_footnotes"],
        "endnotes_lost": original_assets["has_endnotes"] and not changed_assets["has_endnotes"],
        "source_media_files": original_assets["media_files"],
        "revised_media_files": changed_assets["media_files"],
        "missing_external_links": sorted(set(original_assets["external_link_targets"]) -
                                         set(changed_assets["external_link_targets"]))[:100],
    }
    comparison["interpretation_warning"] = (
        "Exact-literal deltas are review prompts, not evidence of mistakes: "
        "summary restructuring may remove repeated values or re-express a date, "
        "and a retained literal does not prove the claim's meaning was preserved."
    )
    return comparison


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="Final editable DOCX to audit")
    ap.add_argument("--source", help="Original DOCX for advisory numeric/citation comparison")
    ap.add_argument("--target-pt", type=float, default=12.0, help="Target body/table text size (default: 12)")
    ap.add_argument("--json", help="Write machine-readable audit JSON here")
    ap.add_argument("--strict", action="store_true", help="Exit 2 for font-size violations or unresolved body runs")
    args = ap.parse_args()
    try:
        out = inspect_docx(args.file, args.target_pt)
        out["checked_at_utc"] = datetime.now(timezone.utc).isoformat()
        if args.source:
            origin = inspect_docx(args.source, args.target_pt)
            out["source_comparison"] = compare_source(origin, out)
            out["source_file"] = str(Path(args.source).resolve())
        out.pop("_doc_text", None)
        if args.json:
            Path(args.json).parent.mkdir(parents=True, exist_ok=True)
            Path(args.json).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Document: {out['file']}")
        print(f"Body/table run samples: {out['checked_nonempty_runs']}; "
              f"font violations: {out['size_violations_count']}; "
              f"unresolved: {out['unresolved_font_sizes_count']}")
        print(f"Tables: {len(out['tables'])}; inline figures: {out['inline_shapes']}; "
              f"embedded media: {out['embedded_assets']['media_files']}; "
              f"heading styles: {len(out['headings'])}; "
              f"column-width review alerts: {len(out['table_width_alerts'])}")
        if args.source:
            comp = out["source_comparison"]
            for category, result in comp.items():
                if isinstance(result, dict) and "missing_exact_literals" in result:
                    print(f"Source check [{category}]: {len(result['missing_exact_literals'])} "
                          "unique exact literals absent (manual review)")
        if out["size_violations_count"]:
            print("First deviations:", out["size_violations"][:3])
        if args.strict and (out["size_violations_count"] or out["unresolved_font_sizes_count"]):
            return 2
        return 0
    except Exception as ex:
        print(f"Audit error: {ex}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
