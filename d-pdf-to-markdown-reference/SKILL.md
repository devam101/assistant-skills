---
name: d-pdf-to-markdown-reference
description: Convert a supplied PDF into a lightweight, traceable, reusable UTF-8 Markdown (.md) reference for AI Projects, agents, knowledge bases, or ordinary reading. Use when D requests PDF-to-Markdown conversion, a focused PDF reference for a stated role/task, a complete PDF transcription into Markdown, a lighter AI source file, or regeneration of an existing PDF-derived Markdown reference. With a specific purpose, extract all applicable content; without one, preserve the whole substantive PDF. Do not use for ordinary PDF summarization, PDF edits, or OCR alone unless Markdown is requested.
---

# PDF to Markdown Reference

## Default contract

Create an actual downloadable `.md` file from every supplied accessible PDF. Keep the original PDF unchanged. The conversion has two modes:

- **Focused**: If the user gives a role, scenario, target questions, sections, or a clear intended use, capture the relevant source material, necessary supporting definitions, exact figures, exceptions, conditions, and important cross-references. Omit only demonstrably unrelated material; record the scope and material exclusions. Do not invent user-specific context from D/T/R shared-account memories.
- **Complete**: If the user supplies a PDF without a scope, faithfully transfer **all substantive content** in source order (including detailed passages, tables, appendices, citations, qualifications, and footnotes where meaningful). This is a conversion, *not* a short summary. Do not use personal relevance to shorten a complete conversion.

An explicit mode override takes priority. If no source PDF or accessible source reference is supplied, request the PDF; do not fabricate output. If the user provides multiple PDFs without integration directions, create one `.md` per PDF rather than mixing sources.

Use D-specific assumptions only when the active request is identified as D's. Never incorporate another account user's context. This Skill is for D; its conversion rules themselves are source-grounded rather than personal-opinion-based.

## Workflow

1. **Locate and preflight the exact PDF.** Use conversation attachment, accessible Drive file, or another explicitly authorized source. Check file name, size, pages, text/image mix, rotations, two-column layouts, tables, footnotes, appendices, diagrams, and any existing printed page labels. For PDF handling, follow the installed PDF skill and its render/inspect workflow. For connected PDFs, use their authorized connector. Do not search unrelated documents.
2. **Set scope.** Focused if sufficient intent exists, else complete. State selected mode in output metadata. For focused mode, review the table of contents and entire PDF for *all* relevant sections before choosing pages; not only keyword matches. Keep dependencies/definitions/limits from seemingly unrelated sections when they control the extracted claims.
3. **Extract text with page identity.** Prefer native PDF text; read page-by-page or in appropriate chunks. Use `scripts/extract_pdf_pages.py` when a local searchable PDF is accessible and deterministic page markers help. Its `.txt` is a **draft only**, never a guaranteed correctly ordered or table-faithful Markdown conversion. When tools expose page-oriented source text directly, scripts are unnecessary. For scans, visual reading or OCR only as needed; do not silently transcribe guesswork. For complex layouts, render and inspect pages before deciding reading order.
4. **Build semantic Markdown.** Preserve original titles, heading levels, prose order, numbers, dates, monetary values, units, names, definitions, examples, claims and qualifications. Convert real lists into lists, simple tabular structures into valid Markdown tables, and math/code into readable Markdown equivalents; preserve legal/technical nuances. Do not silently paraphrase, reorganize or compress **complete** mode. Remove only non-substantive running headers/footers, duplicate navigation, and scanning artifacts. Do not treat a concise summary as equivalent to source text.
5. **Source traceability.** Add page references next to sections or individual blocks using `<!-- Source PDF page N -->`. For spans, use `<!-- Source PDF pages N-M -->`. Page numbers refer to 1-based physical PDF pages; when printed page numbers differ, show both or explain the offset in metadata/notes. Preserve external links and bibliographic citations that exist in the PDF, marking uncertain links rather than inventing them.
6. **Figures, tables, and limitations.** Include exact textual labels/data when legible; for figures that cannot be faithfully converted, insert a `[Figure: short supported description; see original PDF p. N]` note. For complicated tables, use labeled records or a clearly described table boundary rather than a misleading broken pipe table. Flag blurred handwriting, OCR uncertainty, missing graphics, unreadable scans, mixed scripts, and non-convertible equations; do not hallucinate missing content. If a critical fact cannot be read, mark `[Unclear in source PDF p. N]`.
7. **Verify against the source.** Read `references/quality-checklist.md`. Check source page count and coverage; inspect first/middle/end pages, all headings, every critical table, numeric/date/definition passage, footnote, figure, and any pages flagged by extraction. Use visual inspection of complex pages. Confirm focused omissions are justified and complete mode has not silently dropped subsections or appendices. Check UTF-8 text and Markdown heading/table syntax. Do not claim percent savings unless measured; size reduction in bytes is not synonymous with token savings.
8. **Deliver and optionally integrate.** Save UTF-8 output as `<source-stem>_reference.md` (or requested filename), and return a working download link and brief report with mode, included PDF pages/sections, key limitations, and source page-count verification. Default **chat download only**. Do not upload, overwrite, replace Project/Drive sources, delete PDFs or edit `AGENTS.md`, `CLAUDE.md`, Project instructions, or sources without explicit authorization. When the user requests integration, point the relevant project to the Markdown file, and retain an original PDF in a Source folder.

For very long PDFs, use a file-writing workflow/chunks with page markers, then combine and verify a single `.md`; split only if necessary or authorized. If processing is partially blocked, deliver only verified content, mark coverage gaps clearly, and never label it a complete conversion.

## Output format

Read `references/output-schema.md` for the frontmatter schema and sample structures. Include source PDF page markers inside the Markdown; a final `## Extraction notes` section documents coverage and any unresolved visual/data conversion issues. Keep external citations or bibliographic references only when present in the source. In focused mode, add `## Scope and exclusions` with the user's declared use and intentionally omitted subjects.

## Reuse and lifecycle

Jeff Su's reference-shelf principle motivates focused extraction: keep a compact `.md` for routine AI work while preserving the complete PDF as the authoritative source. Do **not** present a marketing example such as '90% smaller' as a guaranteed outcome. Regenerate the Markdown when the PDF changes, scope changes, or material factual errors are found. Maintain page-linked provenance, and treat high-stakes PDF details as needing reference to the original source.
