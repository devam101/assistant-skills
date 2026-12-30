#!/usr/bin/env python3
"""Create a source-faithful A4 reading pack with cover, TOC and section bookmarks.


Usage:
    python merge_reading_pack.py manifest.json --output /path/pack.pdf


Manifest: {"title": "...", "sources": [{"label": "...", "path": "/path/file.pdf"}]}
Requires: pypdf>=4 and reportlab. Does not access the network or change originals.
"""


import argparse
import html
import io
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


from pypdf import PdfReader, PdfWriter, Transformation
from pypdf._page import PageObject
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph




@dataclass
class Source:
    label: str
    path: Path
    reader: PdfReader
    pages: int




def load_manifest(path: Path) -> tuple[dict[str, Any], list[Source]]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("Manifest must be a JSON object.")
    title = manifest.get("title")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Manifest needs a nonempty string 'title'.")
    raw_sources = manifest.get("sources")
    if not isinstance(raw_sources, list) or not raw_sources:
        raise ValueError("Manifest needs a nonempty array 'sources'.")


    sources: list[Source] = []
    for idx, entry in enumerate(raw_sources, 1):
        if not isinstance(entry, dict):
            raise ValueError(f"Source {idx} must be an object.")
        label = entry.get("label")
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"Source {idx} needs a nonempty label.")
        raw_path = entry.get("path")
        if not isinstance(raw_path, str) or not raw_path.strip():
            raise ValueError(f"Source {idx} needs a valid file path.")
        source_path = Path(raw_path).expanduser().resolve()
        if not source_path.is_file():
            raise FileNotFoundError(f"Source {idx} does not exist: {source_path}")
        try:
            reader = PdfReader(str(source_path), strict=False)
            if reader.is_encrypted and not reader.decrypt(""):
                raise ValueError("The source is password-protected.")
            pages = len(reader.pages)
        except Exception as exc:
            raise ValueError(f"Cannot read PDF source {idx}: {source_path}: {exc}") from exc
        if pages == 0:
            raise ValueError(f"Source {idx} has no PDF pages.")
        sources.append(Source(label=label.strip(), path=source_path, reader=reader, pages=pages))
    return manifest, sources




def register_font(path: str | None) -> str:
    if path is None:
        return "Helvetica"
    file_path = Path(path).expanduser().resolve()
    if not file_path.is_file():
        raise FileNotFoundError(f"TTF font not found: {file_path}")
    pdfmetrics.registerFont(TTFont("ReadingPackFont", str(file_path)))
    return "ReadingPackFont"




def text_style(font: str, *, size: int = 11, leading: int = 16) -> ParagraphStyle:
    return ParagraphStyle(
        "ReadingPackText",
        fontName=font,
        fontSize=size,
        leading=leading,
        textColor=colors.HexColor("#253650"),
        alignment=TA_LEFT,
        spaceBefore=0,
        spaceAfter=0,
    )




def paragraphs_and_page_groups(sources: list[Source], font: str):
    style = text_style(font, size=11, leading=16)
    rows: list[tuple[Source, Paragraph, float]] = []
    for source in sources:
        paragraph = Paragraph(html.escape(source.label), style)
        _, h = paragraph.wrap(438, 10000)
        needed = max(28, h + 14)
        if needed > 610:
            raise ValueError(f"Source label too long for TOC page: {source.label[:80]}")
        rows.append((source, paragraph, needed))
    groups: list[list[tuple[Source, Paragraph, float]]] = []
    group: list[tuple[Source, Paragraph, float]] = []
    filled = 0.0
    for row in rows:
        if group and filled + row[2] > 610:
            groups.append(group)
            group = []
            filled = 0.0
        group.append(row)
        filled += row[2]
    if group:
        groups.append(group)
    return groups




def draw_front_matter(manifest: dict, sources: list[Source], font: str):
    """Generate one A4 cover and one or more TOC pages, with actual page offsets."""
    groups = paragraphs_and_page_groups(sources, font)
    intro_pages = 1 + len(groups)
    start_pages: dict[str, int] = {}
    count = intro_pages + 1  # physical PDF page number, 1-based
    for idx, source in enumerate(sources):
        start_pages[str(idx)] = count
        count += source.pages


    memory = io.BytesIO()
    c = canvas.Canvas(memory, pagesize=A4)
    w, h = A4
    c.setTitle(str(manifest["title"]))
    c.setAuthor("Reading & Thinking Assistant")


    # Cover page
    c.setFillColor(colors.HexColor("#173051"))
    c.rect(0, h - 27, w, 27, fill=1, stroke=0)
    c.setStrokeColor(colors.HexColor("#bdcbd9"))
    c.setLineWidth(1)
    c.line(66, h - 235, w - 66, h - 235)
    c.setFillColor(colors.HexColor("#173051"))
    title_style = ParagraphStyle(
        "CoverTitle", fontName=font, fontSize=23, leading=29,
        textColor=colors.HexColor("#173051"), alignment=TA_CENTER,
    )
    title = Paragraph(html.escape(manifest["title"]), title_style)
    _, title_height = title.wrap(w - 120, 400)
    title.drawOn(c, 60, h - 204 - title_height)
    subtitle = str(manifest.get("subtitle", "A4 reference reading pack"))
    sub = Paragraph(html.escape(subtitle), ParagraphStyle(
        "CoverSubtitle", fontName=font, fontSize=12, leading=17,
        textColor=colors.HexColor("#53677d"), alignment=TA_CENTER,
    ))
    _, sub_h = sub.wrap(w - 140, 200)
    sub.drawOn(c, 70, h - 278 - sub_h)
    c.setFont(font, 11)
    c.setFillColor(colors.HexColor("#53677d"))
    c.drawCentredString(w / 2, 175, f"{len(sources)} sources  |  {sum(s.pages for s in sources)} source pages")
    if manifest.get("date_label"):
        c.drawCentredString(w / 2, 151, str(manifest["date_label"]))
    c.showPage()


    # Contents pages
    for group_num, group in enumerate(groups, 1):
        c.setFillColor(colors.HexColor("#173051"))
        c.setFont(font, 18)
        c.drawString(60, h - 72, "Contents" if group_num == 1 else "Contents (continued)")
        c.setStrokeColor(colors.HexColor("#b9c8d7"))
        c.line(60, h - 92, w - 60, h - 92)
        y = h - 130
        for source, paragraph, needed in group:
            idx = next(i for i, candidate in enumerate(sources) if candidate is source)
            _, paragraph_height = paragraph.wrap(438, 10000)
            paragraph.drawOn(c, 62, y - paragraph_height)
            c.setFillColor(colors.HexColor("#52657c"))
            c.setFont(font, 10)
            right_label = str(start_pages[str(idx)])
            c.drawRightString(w - 62, y - min(13, paragraph_height / 2), right_label)
            c.setStrokeColor(colors.HexColor("#e2e8ee"))
            c.line(60, y - needed + 4, w - 60, y - needed + 4)
            y -= needed
        c.setFillColor(colors.HexColor("#8792a0"))
        c.setFont(font, 9)
        c.drawString(60, 47, "Source pages are scaled proportionally to fit A4.")
        c.drawRightString(w - 60, 47, str(1 + group_num))
        c.showPage()
    c.save()
    memory.seek(0)
    return PdfReader(memory), intro_pages, start_pages




def fit_a4(page: PageObject) -> PageObject:
    """Create a landscape/portrait-safe portrait A4 page without stretching/cropping."""
    try:
        if int(page.get("/Rotate", 0) or 0) % 360:
            page.transfer_rotation_to_content()
    except Exception as exc:
        raise ValueError(f"Could not normalise a rotated source page: {exc}") from exc


    source_w = float(page.mediabox.width)
    source_h = float(page.mediabox.height)
    if source_w <= 0 or source_h <= 0:
        raise ValueError("Invalid PDF page size")
    width, height = A4
    scale = min(width / source_w, height / source_h)
    tx = (width - source_w * scale) / 2
    ty = (height - source_h * scale) / 2
    page.add_transformation(Transformation().scale(scale, scale).translate(tx, ty))
    result = PageObject.create_blank_page(width=width, height=height)
    result.merge_page(page)
    return result




def make_pack(manifest_path: Path, output_path: Path, font_path: str | None, keep_sizes: bool) -> dict:
    manifest, sources = load_manifest(manifest_path)
    font = register_font(font_path)
    front, front_count, first_page_lookup = draw_front_matter(manifest, sources, font)
    if output_path.resolve() in {s.path for s in sources}:
        raise ValueError("Refusing to overwrite a source PDF.")


    writer = PdfWriter()
    writer.add_metadata({"/Title": str(manifest["title"]), "/Creator": "D Reading & Thinking Assistant"})
    for page in front.pages:
        writer.add_page(page)
    writer.add_outline_item("Contents", 1)
    for idx, source in enumerate(sources):
        writer.add_outline_item(source.label, front_count + sum(s.pages for s in sources[:idx]))
        for original_page in source.reader.pages:
            writer.add_page(original_page if keep_sizes else fit_a4(original_page))


    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("wb") as file:
        writer.write(file)


    check = PdfReader(str(output_path))
    expected = front_count + sum(s.pages for s in sources)
    if len(check.pages) != expected:
        raise RuntimeError(f"Page count mismatch: expected {expected}, got {len(check.pages)}")
    if not keep_sizes:
        for p in check.pages:
            if abs(float(p.mediabox.width) - A4[0]) > 0.25 or abs(float(p.mediabox.height) - A4[1]) > 0.25:
                raise RuntimeError("A4 page size verification failed")
    return {
        "output": str(output_path.resolve()),
        "front_matter_pages": front_count,
        "source_count": len(sources),
        "source_pages": sum(s.pages for s in sources),
        "total_pages": len(check.pages),
        "sources": [{"title": s.label, "pages": s.pages, "starts_at": first_page_lookup[str(i)]} for i, s in enumerate(sources)],
    }




def main():
    parser = argparse.ArgumentParser(description="Create a verified A4 reading pack from PDF sources.")
    parser.add_argument("manifest", type=Path, help="JSON manifest of title and PDF sources")
    parser.add_argument("--output", required=True, type=Path, help="Destination PDF path")
    parser.add_argument("--font", help="Optional installed .ttf font for non-Latin cover/TOC text")
    parser.add_argument("--keep-page-sizes", action="store_true", help="Retain original source page sizes instead of A4 fitting")
    args = parser.parse_args()
    try:
        result = make_pack(args.manifest.resolve(), args.output.resolve(), args.font, args.keep_page_sizes)
    except Exception as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))




if __name__ == "__main__":
    main()
