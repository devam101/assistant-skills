#!/usr/bin/env python3
"""Create clean document-scan PDFs from photos or scanned PDFs.

Default style approximates Adobe Scan's Whiteboard look:
- page-edge detection + perspective correction
- illumination/shadow normalization
- near-white neutral paper
- preserved meaningful colour and handwriting
- modest sharpening
"""

from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

import cv2
import fitz  # PyMuPDF
import numpy as np
from PIL import Image


IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp"}


def _imread(path: Path) -> np.ndarray:
    data = np.fromfile(str(path), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Could not read image: {path}")
    return img


def _order_points(pts: np.ndarray) -> np.ndarray:
    pts = np.asarray(pts, dtype=np.float32).reshape(4, 2)
    s = pts.sum(axis=1)
    d = np.diff(pts, axis=1).ravel()
    rect = np.zeros((4, 2), dtype=np.float32)
    rect[0] = pts[np.argmin(s)]      # top-left
    rect[2] = pts[np.argmax(s)]      # bottom-right
    rect[1] = pts[np.argmin(d)]      # top-right
    rect[3] = pts[np.argmax(d)]      # bottom-left
    return rect


def _quad_score(quad: np.ndarray, image_shape: Sequence[int]) -> float:
    h, w = image_shape[:2]
    area = abs(cv2.contourArea(quad.astype(np.float32)))
    image_area = float(h * w)
    if image_area <= 0:
        return 0.0
    rect = _order_points(quad)
    # Favor large quads with four corners spread near image extents.
    coverage = area / image_area
    margin = 0.05 * min(h, w)
    touches = 0
    for x, y in rect:
        if x < margin or y < margin or x > w - margin or y > h - margin:
            touches += 1
    return coverage + 0.02 * touches


def detect_page_quad(img: np.ndarray) -> np.ndarray | None:
    """Return 4x2 page corner coordinates in original image pixels."""
    h0, w0 = img.shape[:2]
    max_dim = max(h0, w0)
    scale = 1.0 if max_dim <= 1800 else 1800.0 / max_dim
    small = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    h, w = small.shape[:2]

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Combine edge and bright-paper masks for robustness on dark desks and shadows.
    edges = cv2.Canny(gray, 45, 140)
    edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8), iterations=2)

    # Bright-paper mask based on local luminance, then close gaps from text/shadows.
    p55 = float(np.percentile(gray, 55))
    thresh_val = max(105.0, min(220.0, p55))
    _, bright = cv2.threshold(gray, thresh_val, 255, cv2.THRESH_BINARY)
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8), iterations=2)
    bright = cv2.morphologyEx(bright, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8), iterations=1)

    masks = [edges, bright]
    best: Tuple[float, np.ndarray] | None = None

    for mask in masks:
        contours, _ = cv2.findContours(mask, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        contours = sorted(contours, key=cv2.contourArea, reverse=True)[:25]
        for c in contours:
            area = cv2.contourArea(c)
            if area < 0.18 * h * w:
                continue
            peri = cv2.arcLength(c, True)
            for eps_factor in (0.015, 0.02, 0.03, 0.045):
                approx = cv2.approxPolyDP(c, eps_factor * peri, True)
                if len(approx) == 4 and cv2.isContourConvex(approx):
                    quad = approx.reshape(4, 2).astype(np.float32)
                    score = _quad_score(quad, small.shape)
                    if best is None or score > best[0]:
                        best = (score, quad)
                    break

    if best is None:
        # Fallback: min-area rectangle around the largest plausible bright region.
        contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            c = max(contours, key=cv2.contourArea)
            if cv2.contourArea(c) >= 0.25 * h * w:
                rect = cv2.minAreaRect(c)
                quad = cv2.boxPoints(rect).astype(np.float32)
                best = (_quad_score(quad, small.shape), quad)

    if best is None or best[0] < 0.28:
        return None

    quad = best[1] / scale
    return _order_points(quad)


def perspective_crop(img: np.ndarray, quad: np.ndarray) -> np.ndarray:
    rect = _order_points(quad)
    tl, tr, br, bl = rect
    width_a = np.linalg.norm(br - bl)
    width_b = np.linalg.norm(tr - tl)
    height_a = np.linalg.norm(tr - br)
    height_b = np.linalg.norm(tl - bl)
    max_w = int(round(max(width_a, width_b)))
    max_h = int(round(max(height_a, height_b)))
    if max_w < 100 or max_h < 100:
        return img.copy()
    dst = np.array([[0, 0], [max_w - 1, 0], [max_w - 1, max_h - 1], [0, max_h - 1]], dtype=np.float32)
    m = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(img, m, (max_w, max_h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return warped


def _trim_dark_border(img: np.ndarray, max_fraction: float = 0.035) -> np.ndarray:
    """Trim thin residual dark border after perspective crop without eating page content."""
    h, w = img.shape[:2]
    if h < 100 or w < 100:
        return img
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    v = hsv[:, :, 2]

    max_y = max(1, int(h * max_fraction))
    max_x = max(1, int(w * max_fraction))

    def row_is_border(y: int) -> bool:
        row = v[y, :]
        return float(np.mean(row < 70)) > 0.55 and float(np.mean(row)) < 155

    def col_is_border(x: int) -> bool:
        col = v[:, x]
        return float(np.mean(col < 70)) > 0.55 and float(np.mean(col)) < 155

    top = 0
    while top < max_y and row_is_border(top):
        top += 1
    bottom = h
    while h - bottom < max_y and bottom - 1 > top and row_is_border(bottom - 1):
        bottom -= 1
    left = 0
    while left < max_x and col_is_border(left):
        left += 1
    right = w
    while w - right < max_x and right - 1 > left and col_is_border(right - 1):
        right -= 1

    if top + 5 < bottom and left + 5 < right:
        return img[top:bottom, left:right]
    return img


def _odd_kernel_for(img: np.ndarray, frac: float = 0.055, min_k: int = 31, max_k: int = 151) -> int:
    h, w = img.shape[:2]
    k = int(round(min(h, w) * frac))
    k = max(min_k, min(max_k, k))
    if k % 2 == 0:
        k += 1
    return k


def whiteboard_enhance(img: np.ndarray) -> np.ndarray:
    """Adobe-Scan-like colour-preserving Whiteboard enhancement."""
    # Keep a lightly denoised source for colour, while normalizing only luminance.
    src = cv2.bilateralFilter(img, 5, 20, 20)
    lab = cv2.cvtColor(src, cv2.COLOR_BGR2LAB)
    l = lab[:, :, 0]

    # Estimate broad illumination with a very large Gaussian so paper texture/text
    # are not mistaken for background. Division removes shadows and page gradients.
    sigma = max(22.0, min(70.0, min(img.shape[:2]) * 0.055))
    bg = cv2.GaussianBlur(l, (0, 0), sigmaX=sigma, sigmaY=sigma)
    norm = cv2.divide(l, np.maximum(bg, 1), scale=244.0)
    norm = norm.astype(np.float32)

    # Mild black-point/white-point stretch. Keep mid greys intact.
    lo = float(np.percentile(norm, 0.35))
    hi = float(np.percentile(norm, 99.65))
    lo = min(max(lo, 18.0), 65.0)
    hi = max(min(hi, 252.0), 225.0)
    if hi - lo > 20:
        norm = (norm - lo) * (255.0 / (hi - lo))
    norm = np.clip(norm, 0, 255)

    # Use the source HSV to distinguish meaningful colour from bright neutral paper.
    hsv_src = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
    hch = hsv_src[:, :, 0]
    sch = hsv_src[:, :, 1].astype(np.float32)
    src_v = hsv_src[:, :, 2].astype(np.float32)

    # Push only bright/neutral regions strongly toward white. Grey fills and
    # dark header bands remain because their normalized luminance stays lower.
    neutral = np.clip((70.0 - sch) / 70.0, 0.0, 1.0)
    bright = np.clip((norm - 205.0) / 42.0, 0.0, 1.0)
    paper_w = neutral * bright
    norm = norm + paper_w * (255.0 - norm) * 0.92

    # Reduce colour cast in bright paper, but preserve saturated pen/fills and
    # any darker intentionally coloured areas.
    color_keep = np.maximum(
        np.clip((sch - 35.0) / 90.0, 0.0, 1.0),
        np.clip((208.0 - norm) / 95.0, 0.0, 1.0),
    )
    s_new = sch * (0.18 + 0.82 * color_keep)

    hsv_out = cv2.merge([
        hch,
        np.clip(s_new, 0, 255).astype(np.uint8),
        np.clip(norm, 0, 255).astype(np.uint8),
    ])
    enhanced = cv2.cvtColor(hsv_out, cv2.COLOR_HSV2BGR)

    # Very modest unsharp mask: enough to lift text/table borders without halos.
    blur = cv2.GaussianBlur(enhanced, (0, 0), 0.8)
    sharp = cv2.addWeighted(enhanced, 1.10, blur, -0.10, 0)
    return sharp


def natural_enhance(img: np.ndarray) -> np.ndarray:
    """Gentler cleanup for users who do not want Whiteboard treatment."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=1.2, tileGridSize=(8, 8)).apply(l)
    out = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)
    blur = cv2.GaussianBlur(out, (0, 0), 0.9)
    return cv2.addWeighted(out, 1.12, blur, -0.12, 0)


def process_page(img: np.ndarray, crop_mode: str, style: str) -> np.ndarray:
    page = img
    if crop_mode == "auto":
        quad = detect_page_quad(page)
        if quad is not None:
            page = perspective_crop(page, quad)
            page = _trim_dark_border(page)
    elif crop_mode != "none":
        raise ValueError(f"Unsupported crop mode: {crop_mode}")

    if style == "whiteboard":
        page = whiteboard_enhance(page)
    elif style == "natural":
        page = natural_enhance(page)
    elif style == "none":
        page = page.copy()
    else:
        raise ValueError(f"Unsupported style: {style}")
    return page


def render_pdf_pages(path: Path, dpi: int) -> Iterable[np.ndarray]:
    doc = fitz.open(path)
    if doc.page_count == 0:
        raise ValueError(f"PDF has no pages: {path}")
    matrix = fitz.Matrix(dpi / 72.0, dpi / 72.0)
    for i in range(doc.page_count):
        page = doc.load_page(i)
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        if pix.n == 4:
            arr = cv2.cvtColor(arr, cv2.COLOR_RGBA2BGR)
        else:
            arr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
        yield arr
    doc.close()


def collect_pages(inputs: Sequence[Path], dpi: int) -> List[np.ndarray]:
    pages: List[np.ndarray] = []
    for path in inputs:
        ext = path.suffix.lower()
        if ext == ".pdf":
            pages.extend(render_pdf_pages(path, dpi=dpi))
        elif ext in IMAGE_EXTS:
            pages.append(_imread(path))
        else:
            raise ValueError(f"Unsupported input type: {path}")
    return pages


def save_pdf(pages_bgr: Sequence[np.ndarray], output: Path, dpi: int) -> None:
    if not pages_bgr:
        raise ValueError("No pages to save")
    output.parent.mkdir(parents=True, exist_ok=True)

    pil_pages: List[Image.Image] = []
    for bgr in pages_bgr:
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        pil_pages.append(Image.fromarray(rgb).convert("RGB"))

    first, rest = pil_pages[0], pil_pages[1:]
    first.save(
        output,
        "PDF",
        save_all=True,
        append_images=rest,
        resolution=float(dpi),
        quality=95,
        subsampling=0,
        optimize=True,
    )


def save_previews(pages_bgr: Sequence[np.ndarray], preview_dir: Path) -> None:
    preview_dir.mkdir(parents=True, exist_ok=True)
    for i, page in enumerate(pages_bgr, start=1):
        out = preview_dir / f"page_{i:02d}.jpg"
        ok, enc = cv2.imencode(".jpg", page, [cv2.IMWRITE_JPEG_QUALITY, 94])
        if not ok:
            raise RuntimeError(f"Could not encode preview {i}")
        enc.tofile(str(out))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Crop and Whiteboard-enhance document photos into a PDF.")
    p.add_argument("inputs", nargs="+", type=Path, help="Input images and/or PDFs in desired page order")
    p.add_argument("--output", required=True, type=Path, help="Output PDF path")
    p.add_argument("--style", choices=["whiteboard", "natural", "none"], default="whiteboard")
    p.add_argument("--crop-mode", choices=["auto", "none"], default="auto")
    p.add_argument("--dpi", type=int, default=300, help="PDF/render DPI (default: 300)")
    p.add_argument("--preview-dir", type=Path, default=None, help="Optional directory for processed JPG previews")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    if args.dpi < 100 or args.dpi > 600:
        print("ERROR: --dpi must be between 100 and 600", file=sys.stderr)
        return 2
    for path in args.inputs:
        if not path.exists():
            print(f"ERROR: input not found: {path}", file=sys.stderr)
            return 2
    try:
        pages = collect_pages(args.inputs, dpi=args.dpi)
        processed = [process_page(p, args.crop_mode, args.style) for p in pages]
        save_pdf(processed, args.output, dpi=args.dpi)
        if args.preview_dir is not None:
            save_previews(processed, args.preview_dir)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Created {args.output} ({len(processed)} page(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
