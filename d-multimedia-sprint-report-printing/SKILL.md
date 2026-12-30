---
name: d-multimedia-sprint-report-printing
description: "Export and combine the four approved sprint-report sources into one verified print packet."
---

# Multimedia Sprint Report Printing

Use only for a requested print or export packet. Resolve the current sprint plan and previous sprint report sources using verified dates and the private source registry. Obtain these four approved PDF exports in order: current planning sheet, previous sprint presentation, previous sprint report workbook, and stand-up report.

Use each source's print layout and verify orientation, scope, page count, cropping, and readability before merging. Preserve original pages. If a source is missing, flag it and keep any partial packet clearly labelled. The optional bundled [combiner](scripts/combine_pdfs.py) takes the four PDF inputs in order and a separate output path. It needs Python and pypdf.

Verify the final page-count sum, section order, and file readability. Do not silently substitute current and previous sprint artifacts. Save or deliver only to the approved destination. No recurring schedule is included.

Optional helper dependencies are listed in [requirements](requirements.txt).
