#!/usr/bin/env python3
"""Apply exact text highlights to a DOCX while preserving package formatting.

Usage:
  python highlight_docx.py input.docx mapping.json output.docx

mapping.json:
{
  "highlights": [
    {"text": "Step 1 — Understanding", "color": "yellow"},
    {"text": "Video Story Screening", "color": "cyan", "occurrence": 1},
    {"text": "Video Story Screening", "color": "cyan", "occurrence": 2}
  ]
}

If a text occurs multiple times, occurrence is 1-based and required.
Allowed colors for this workflow: yellow, cyan, green.
"""

import copy
import json
import sys
import zipfile
from pathlib import Path
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}
XMLSPACE = "{http://www.w3.org/XML/1998/namespace}space"
ALLOWED = {"yellow", "cyan", "green"}


def q(tag):
    return f"{{{W}}}{tag}"


def paragraph_text(p):
    return "".join(p.xpath(".//w:t/text()", namespaces=NS))


def set_run_text(run, text):
    for child in list(run):
        if child.tag != q("rPr"):
            run.remove(child)
    t = etree.SubElement(run, q("t"))
    if text.startswith(" ") or text.endswith(" "):
        t.set(XMLSPACE, "preserve")
    t.text = text


def set_highlight(run, color):
    rpr = run.find(q("rPr"))
    if rpr is None:
        rpr = etree.Element(q("rPr"))
        run.insert(0, rpr)
    for old in rpr.findall(q("highlight")):
        rpr.remove(old)
    hl = etree.SubElement(rpr, q("highlight"))
    hl.set(q("val"), color)


def highlight_range(p, start, end, color):
    full = paragraph_text(p)
    runs = []
    pos = 0
    for run in p.xpath(".//w:r", namespaces=NS):
        txt = "".join(run.xpath(".//w:t/text()", namespaces=NS))
        if not txt:
            continue
        runs.append((run, pos, pos + len(txt), txt))
        pos += len(txt)
    if pos != len(full):
        raise RuntimeError("Unable to map paragraph text to runs safely")

    for run, rs, re, txt in list(runs):
        ov_s = max(start, rs)
        ov_e = min(end, re)
        if ov_s >= ov_e:
            continue
        a, b = ov_s - rs, ov_e - rs
        if a == 0 and b == len(txt):
            set_highlight(run, color)
            continue

        parent = run.getparent()
        idx = parent.index(run)
        pieces = []
        if a:
            pieces.append((txt[:a], None))
        pieces.append((txt[a:b], color))
        if b < len(txt):
            pieces.append((txt[b:], None))

        new_runs = []
        for seg, seg_color in pieces:
            if not seg:
                continue
            nr = copy.deepcopy(run)
            set_run_text(nr, seg)
            if seg_color:
                set_highlight(nr, seg_color)
            new_runs.append(nr)

        parent.remove(run)
        for off, nr in enumerate(new_runs):
            parent.insert(idx + off, nr)


def resolve_target(paras, text, occurrence=None):
    hits = []
    for p_idx, p in enumerate(paras):
        ptxt = paragraph_text(p)
        pos = 0
        while True:
            i = ptxt.find(text, pos)
            if i < 0:
                break
            hits.append((p_idx, p, i))
            pos = i + max(1, len(text))
    if not hits:
        raise ValueError(f"Cue not found: {text!r}")
    if occurrence is None:
        if len(hits) != 1:
            raise ValueError(
                f"Cue occurs {len(hits)} times; specify 1-based occurrence: {text!r}"
            )
        return hits[0]
    if occurrence < 1 or occurrence > len(hits):
        raise ValueError(
            f"Occurrence {occurrence} out of range (found {len(hits)}): {text!r}"
        )
    return hits[occurrence - 1]


def main():
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr)
        raise SystemExit(2)
    src, mapping_path, out = map(Path, sys.argv[1:])
    mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
    cues = mapping.get("highlights", [])
    if not cues:
        raise ValueError("mapping.json contains no highlights")

    with zipfile.ZipFile(src, "r") as zin:
        root = etree.fromstring(zin.read("word/document.xml"))
        paras = root.xpath(".//w:p", namespaces=NS)

        report = []
        for cue in cues:
            text = cue["text"]
            color = cue["color"]
            occurrence = cue.get("occurrence")
            if color not in ALLOWED:
                raise ValueError(f"Unsupported color {color!r}; use {sorted(ALLOWED)}")
            p_idx, p, start = resolve_target(paras, text, occurrence)
            highlight_range(p, start, start + len(text), color)
            report.append({"paragraph_index": p_idx, "text": text, "color": color})

        out_xml = etree.tostring(
            root, xml_declaration=True, encoding="UTF-8", standalone="yes"
        )
        with zipfile.ZipFile(out, "w") as zout:
            for item in zin.infolist():
                data = out_xml if item.filename == "word/document.xml" else zin.read(item.filename)
                zout.writestr(item, data)

    print(json.dumps({"output": str(out), "applied": report}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
