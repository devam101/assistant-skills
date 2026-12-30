# Source formats, transformation routing, and destination safeguards

## Input-to-output decision table

| Source | Acquire and inspect | Editable deliverable | Original-update default |
| --- | --- | --- | --- |
| Uploaded `.docx` | Open actual bytes; inspect Word structure, styles, tables and page render | Updated `.docx`; optional PDF | Return revised document; cannot assume a conversation upload overwrites the person's local original |
| Editable Library `.docx` | Retrieve current version and exact ID; programmatically review/export as needed | `.docx`; optional PDF | Replace exact original **only** if Editor rights and supported version-safe replacement operation are verified |
| Text-based `.pdf` | Read/extract text, tables, figures, layout and citations; render pages | New editable `.docx`; optional PDF | PDF is input, not an editable original; do not silently overwrite it |
| Scanned `.pdf` | Render pages and inspect native image-based content; apply OCR only when necessary | New editable `.docx`; optional PDF | Keep source PDF intact; disclose uncertain recognitions and request human review for low-confidence text |
| Connected Google Doc | Fetch exact document through Google Drive/Docs connector; inspect body, tabs, tables, links, heading hierarchy, comments/notes and access | Update Google Doc in place when safe; export editable `.docx` (optional PDF) | Preserve exact document ID only if permission and editing fidelity are demonstrated; otherwise leave original intact and deliver a separate DOCX |

## Ingestion

- Read the DOCX skill's instructions when creating/editing Word; read the PDF skill when extracting/editing PDF. Use those skills' prescribed render/verification workflows.
- For `.docx`, prefer `python-docx` for safe structural edits and OOXML only for unsupported features; avoid rebuilding from plain text when linked notes, comments, images, fields, tables, or formatting would be lost.
- For `.pdf`, first identify whether content is digital text or page images. Build a faithful source map by page and heading. Recreate layout into *editable Word*, not a PDF that merely embeds each page as a static screenshot. Preserve original figures with clear resolution or redraw from verifiable source data. If tables cannot be reliably extracted, inspect the page image and transcribe with validation. Do not silently fill gaps.
- For Google Docs, discover the available connected tools and their exact schemas before use. Select the connector method with the strongest preservation of Docs structure, tabs, links, tables, revisions, and media. Do not claim that an API supports in-place replacement or detailed formatting without checking.
- Inspect not only parsed text but page images in representative tricky areas (dense figures/tables, references, multi-column pages); parsed text can misorder columns or omit diagrams.

## Safe original-update decision

1. **Identify the exact original** by confirmed connector ID or versioned Library file ID, not title alone. Treat similarly named files as different objects.
2. **Confirm edit rights.** A share URL or readable document does not imply edit permission.
3. **Confirm fidelity.** Can the available connector update the original without stripping media, tab structure, footnotes, links, comments, headers or table formatting? If unknown, do not overwrite.
4. **Preserve rollback.** Prefer native revision history, a version-aware update, or a user-approved backup; do not delete original or old versions.
5. **Apply to the exact original** if and only if 1-4 hold and an edit was requested. Re-fetch/check result and document ID after writing. Do not create a silent copy and call it an update.
6. **Fallback:** if editing is unsupported or risks destructive conversion, leave original intact; deliver the generated DOCX and plainly state why it could not be updated in place.

## Google Docs specifics

- Some Docs contain **multiple tabs**; enumerate and preserve them or require an explicit decision about converting them to Word sections. Never silently drop tabs.
- Google Docs drawings, embedded charts, and unusual objects may not export as editable Word drawings. Preserve representation and source data, then verify render parity.
- When export is available, inspect exported `.docx` carefully. Avoid overpromising preservation of Docs comments, suggestions, version history, or embedded application objects.
- When write tools only support text insertion but not rich layout, keep original unchanged rather than flattening visual structure.

## Deliverable naming

- Editable Word is the normal portable deliverable; use a clear name such as `Document_Title_Visual_Refined.docx` for non-in-place outputs.
- Create a PDF only if the user asks or explicitly wants a print-ready secondary copy; never substitute a PDF for editable Word.
- For changed original Google Docs, provide its verified link; for modified Library files, provide its verified file reference or link; for generated container artifacts, only provide a download link after verifying the exact path.
