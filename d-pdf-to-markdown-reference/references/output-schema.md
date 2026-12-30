# Markdown reference: required structure

Use plain UTF-8 text and GitHub-flavored Markdown where practical.

```markdown
---
source_file: "original.pdf"
source_type: pdf
source_pdf_pages: 42
extraction_mode: complete
intended_use: "Entire document"  # or user's precise scope
processed_date: 2026-10-20
---

# Original PDF title

> Original source: `original.pdf` | Physical PDF pages: 1-42
> Coverage: Full substantive PDF. Check source PDF for non-text graphics.

## Section title
<!-- Source PDF pages 1-2 -->

[Faithful text, tables, code and lists]

### Subsection title
<!-- Source PDF page 3 -->

| Field | Value |
| --- | --- |
| Exact number | 1,234 |

[Figure: labeled schematic present; consult original PDF p. 4]

## Extraction notes
- Coverage: ...
- Physical page numbering: 1-based; printed page numbers differ by ... (if relevant)
- Review flags: ...
```

For focused conversions, replace `extraction_mode: complete` with `focused`, record user's precise intended use, and add a section near the top:

```markdown
## Scope and exclusions
- Kept: ...
- Intentionally omitted as outside stated purpose: ...
- Source pages reviewed: 1-42.
```

Notes:
- The `source_pdf_pages` count always represents the full source PDF, even when only a subset is kept.
- Quote YAML values that might be parsed as dates, numbers or punctuation unless typed intentionally.
- Page markers use physical 1-based PDF page indexes, not inferred printed folios.
- Where source passages straddle pages, annotate the actual span. Do not imply the entire long section is on one page.
- Avoid table pipes that obscure merged cells, hierarchies or row meaning; use a block/field representation if needed.
- Do not include image URLs pointing to temporary/local paths in the Markdown delivered as a standalone reference.
- The output may be larger than the input in some PDFs; prioritize faithful content over a claimed size target.
