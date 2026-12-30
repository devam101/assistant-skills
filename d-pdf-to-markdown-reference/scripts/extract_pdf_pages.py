#!/usr/bin/env python3
"""Create a page-numbered TEXT DRAFT from a searchable PDF.

This is deliberately *not* an automatic PDF-to-Markdown converter. Verify all
reading order, tables, headings, figures, Unicode and citations visually before
turning the draft into the final Markdown reference.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


def extract(input_pdf: Path, output_text: Path, min_chars: int = 60) -> tuple[int, list[int]]:
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("Requires PyMuPDF (pip install pymupdf)") from exc

    if not input_pdf.is_file() or input_pdf.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF file: {input_pdf}")

    pages_needing_review: list[int] = []
    with fitz.open(input_pdf) as doc:
        if doc.is_encrypted and doc.needs_pass:
            raise ValueError("PDF is password protected. Obtain authorized access first.")
        out = [f"SOURCE: {input_pdf.name}\nPHYSICAL PDF PAGES: {len(doc)}\n"]
        for page_index, page in enumerate(doc, start=1):
            txt = page.get_text("text", sort=True).strip()
            if len(txt) < min_chars:
                pages_needing_review.append(page_index)
            if not txt:
                txt = "[NO EXTRACTABLE TEXT - REVIEW SOURCE PAGE AS IMAGE]"
            out.append(f"\n=== PHYSICAL PDF PAGE {page_index} / {len(doc)} ===\n\n{txt}\n")
        page_count = len(doc)
    output_text.parent.mkdir(parents=True, exist_ok=True)
    output_text.write_text("\n".join(out), encoding="utf-8")
    return page_count, pages_needing_review


def main() -> int:
    ap = argparse.ArgumentParser(description="Create a raw, page-marked text draft for manual/AI Markdown restructuring")
    ap.add_argument("input_pdf", type=Path)
    ap.add_argument("--output", type=Path, required=True, help="Output .txt draft (NOT finished Markdown)")
    ap.add_argument("--min-chars", type=int, default=60, help="Minimum chars per page before flagging visual review")
    args = ap.parse_args()
    if args.output.suffix.lower() != ".txt":
        ap.error("The draft output must end with .txt to avoid confusing it with verified Markdown")
    try:
        count, flagged = extract(args.input_pdf, args.output, args.min_chars)
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote page-labeled DRAFT for {count} PDF pages to: {args.output}")
    print(f"Pages requiring visual inspection or OCR evaluation: {flagged or 'none by char count'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
