#!/usr/bin/env python3
"""Merge four already-QA'd PDF exports without changing page content or order."""

from __future__ import annotations

import argparse
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def main() -> int:
    parser = argparse.ArgumentParser(description="Combine sprint print-package PDFs in supplied order.")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("pdfs", nargs=4, type=Path, metavar="PDF")
    args = parser.parse_args()

    readers: list[tuple[Path, PdfReader]] = []
    total_pages = 0
    for path in args.pdfs:
        if not path.is_file():
            parser.error(f"missing PDF: {path}")
        if path.stat().st_size == 0:
            parser.error(f"empty PDF: {path}")
        try:
            reader = PdfReader(str(path), strict=False)
            page_count = len(reader.pages)
        except Exception as exc:  # pragma: no cover - depends on malformed external PDFs
            parser.error(f"unreadable PDF {path}: {exc}")
        if page_count == 0:
            parser.error(f"PDF has no pages: {path}")
        readers.append((path, reader))
        total_pages += page_count

    args.output.parent.mkdir(parents=True, exist_ok=True)
    writer = PdfWriter()
    for _, reader in readers:
        for page in reader.pages:
            writer.add_page(page)
    with args.output.open("wb") as handle:
        writer.write(handle)

    verified = PdfReader(str(args.output), strict=False)
    if len(verified.pages) != total_pages:
        raise RuntimeError(f"page-count verification failed: expected {total_pages}, got {len(verified.pages)}")
    print(f"created: {args.output}")
    print(f"pages: {len(verified.pages)}")
    print("order:")
    for index, (path, reader) in enumerate(readers, start=1):
        print(f"  {index}. {path} ({len(reader.pages)} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
