---
name: d-document-scan
description: >-
  Convert photographed paper documents or scanned PDFs into clean multi-page PDFs using a document-scan workflow: detect/crop page edges, correct perspective/rotation, apply an Adobe-Scan-like Whiteboard treatment that makes paper nearly white while preserving dark printed text, table lines, intentional grey/colour headers, and coloured handwriting, then save with the exact user-provided filename and place it in the explicitly provided Google Drive folder. Use when the user asks to scan, crop, clean, whiteboard-enhance, combine document photos into a PDF, replace a prior scan, or file a scan into Drive.
---

# D Document Scan

## Core workflow

1. Confirm the source pages and page order.
2. Require the exact output filename and explicit Google Drive target folder/path or folder URL/ID before the Drive write. If either is missing, ask only for the missing item.
3. Process the pages with `scripts/document_scan.py` using Whiteboard style by default.
4. Render/inspect the result before upload. Do not use OCR as a substitute for visual verification.
5. Resolve the target Drive folder exactly; do not guess among similarly named folders.
6. Upload or replace according to the user's instruction, then verify the final Drive metadata.

## Image treatment

Use the Adobe Scan Whiteboard reference style described in `references/whiteboard-style.md`.

For each photographed page:
- Detect the physical paper boundary and tightly crop to the page.
- Correct perspective so page edges are rectangular and text/table lines are level.
- Correct obvious rotation or skew without cutting off content.
- Suppress desk/table/background, page-edge shadows, uneven illumination, and camera colour cast.
- Make neutral paper areas near-white, but do not erase intentional grey fills, coloured bands, stamps, signatures, highlights, or coloured handwriting.
- Increase local contrast so printed text, table borders, and pen corrections stand out clearly.
- Preserve handwriting shape and colour; do not convert everything to pure black-and-white unless the user explicitly asks.
- Apply modest sharpening only after illumination correction.
- Keep every visible annotation and correction. Never recreate or retype the document content.

For an already-scanned PDF, preserve page content and order; apply only the cleanup needed to reach the same Whiteboard appearance unless the user asks for a different edit.

## PDF assembly and QA

- Preserve the user-given page order.
- Produce one PDF unless the user explicitly asks for separate files.
- Use the exact requested filename with a `.pdf` extension. Use literal spaces and punctuation; never put URL-encoded strings such as `%20` in the Drive filename.
- Use 300 DPI-equivalent output by default for photographed documents.
- Render the final PDF and inspect every page for: clipped edges, missing handwriting, warped tables, over-whitened grey/colour content, residual dark background, unreadable text, or accidental page rotation.
- If the enhancement harms annotations or printed details, reduce whitening/contrast and regenerate rather than accepting the loss.

## Google Drive handling

Treat the user-provided Drive location and filename as authoritative.

- If the user provides a folder URL/ID, use it directly.
- If the user provides a folder structure/path, resolve it with Google Drive search/listing and verify the final parent folder before writing.
- If the user says **replace**, update the existing Drive file in place with the new PDF bytes and rename it in the same operation when needed. Preserve the existing file ID, sharing, and parent folder whenever possible.
- If the user says **upload/add**, create a new file in the target folder.
- If a same-named file already exists and replacement was not explicitly requested, do not silently overwrite it; ask whether to replace or keep both.
- After any Drive write, verify the file name, MIME type, parent folder, and file ID with metadata readback.

## Script usage

For one or more photos:

```bash
python scripts/document_scan.py page1.jpg page2.jpg --output /tmp/output.pdf --style whiteboard --preview-dir /tmp/scan-preview
```

For an existing scanned PDF:

```bash
python scripts/document_scan.py input.pdf --output /tmp/output.pdf --style whiteboard --preview-dir /tmp/scan-preview
```

Use `--crop-mode none` only when the source is already tightly cropped or auto-cropping would remove valid content.

## Completion response

Keep the completion response short. State:
- the final filename,
- that the Whiteboard treatment/cropping was applied,
- the verified Drive folder/location,
- and a Drive link when available.
