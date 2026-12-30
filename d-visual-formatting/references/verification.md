# Document validation and visual QA release gate

## QA is a release requirement, not a promise

A DOCX is not complete merely because it saves successfully. Run structural checks, render every page, inspect the output, fix issues, and re-render until the result is fit to deliver.

## 1. Baseline/source inspection

- Render source pages when possible. Record page size, orientation, columns, chapter map, number of tables/figures, and any original layout defects.
- Build the claim/number/reference inventory from `content-preservation.md` before summarizing.
- Keep notes of exact source anomalies (e.g., bad table layout or malformed headings); do not silently "correct" meaningful content.

## 2. Structural checks in the editable DOCX

Use the included read-only script after writing output:

```bash
python scripts/qa_docx.py final.docx --source original.docx --json /tmp/visual_qa.json --strict
```

For PDF/Google Docs sources, run without `--source` if there is no compatible source DOCX, but still manually compare against extracted text and images.

What the script checks:
- Main-body and table font-size compliance (resolved effective sizes where possible) against the default 12 pt.
- Heading structure, tables, image/graphic counts, and table header-repeat flags.
- Potentially missing numeric literals, exact percentage values, source citation markers, and links compared with original Word source.
- Warnings about large numbers of unnamed/improperly styled headings and inaccessible tables.

**Do not confuse a script pass with scientific fidelity.** Semantically rephrased material, embedded diagrams, footnotes, fields, equations, tracked changes, or linked objects can evade simple text extraction. Manually cross-check key figures, caveats, methods and citations.

## 3. Render/review loop

When available, use the installed Word document skill renderer:

```bash
python /home/oai/skills/docx/render_docx.py final.docx --output_dir /tmp/final_render --emit_pdf
```

- Confirm page PNGs were generated for every page and optional PDF output exists if requested.
- Inspect **every page** for gross layout defects and inspect dense charts, wide tables, footnotes and page transitions at **100% reading size**. The checker or montage is only a navigation aid, not a replacement for reading page images.
- Check no cropped text, text outside page margins, image-text overlap, missing glyphs, floating captions, broken tables, isolated headings, accidental blank pages, unusable figure labels, broken footnote/reference formatting, and giant dead spaces.
- Fix source DOCX, rerender, and repeat. Do not claim "verified" unless these checks were actually carried out.

## 4. Content-fidelity audit

Compare the content ledger against the new version for:

| Category | Pass condition |
| --- | --- |
| Unique findings | Every distinct substantive finding is present in a concise bullet, explanation, data table, diagram or accessible appendix |
| Numbers and statistics | Values, sign, unit, denominator, dates, assumptions, and descriptive vs inferential status retained correctly |
| Citations | Every evidence-backed statement retains a working source path; references and bibliography items are present |
| Limitations | Material caveats, counterarguments, and uncertainty remain visible alongside conclusions |
| Technical detail | Important definitions, procedures, equations, raw record identifiers, scoring keys and schemas preserved |
| Table/figure fidelity | Underlying content remains correct and readable; editorial table merging/splitting does not drop rows |
| Accessibility | Real heading styles, correct language scripts, readable color contrast, repeated headers, useful figure descriptions |
| Editability | Word text, headings and tables remain editable; image-based figures are backed by editable data where possible |

## 5. PDF verification (only if requested)

- Export from the final checked Word document to PDF. Inspect resulting page count and page images, including last pages and wide tables.
- Confirm no unsupported characters became boxes, no charts are clipped, and headings/sources are readable.
- Deliver both Word and PDF links if both were requested; mention if charts themselves are embedded graphics.

## 6. Exact-original-update verification

- Verify edit permission and exact file ID/version before write.
- After update, re-read file/document, verify ID unchanged, and spot-check first and last significant sections plus tables/figures.
- Do not infer an overwrite from successful upload of a *new* file.
- If editing permissions or fidelity checks fail, keep original intact and deliver an updated separate DOCX instead; explain this concretely.

## Delivery checklist

- [ ] User request scope honored (edit now versus analysis-only)
- [ ] Default 12 pt body and table text verified
- [ ] Visuals grounded in source data and explained accessibly
- [ ] All unique findings/quantities/citations accounted for
- [ ] Table column widths selected from actual cell content
- [ ] Whole document re-rendered and visually reviewed
- [ ] Original updated only with verified permission and safe edit
- [ ] Only existing, verified downloadable artifact paths linked
- [ ] Deliverable includes editable `.docx`; `.pdf` only if requested
