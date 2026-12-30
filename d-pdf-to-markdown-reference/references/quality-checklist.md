# PDF-to-Markdown verification checklist

1. **Exact source**: Confirm input path/file ID, page count and known document version. Original file is unchanged.
2. **Coverage by mode**: Complete -> every substantive heading, body section, list, glossary, note, appendix and footnote included; Focused -> scope and exclusions explicitly documented, relevant material located throughout the PDF.
3. **Page provenance**: Every substantial section/block traceable to physical PDF page(s); printed folios distinguished when different.
4. **Numbers**: Reconcile currency, percentages, decimal separators, units, dates, thresholds, formulas, counts, IDs and defined terms. Never auto-correct original values.
5. **Tables**: Check headers, body rows, cells, rowspan/colspan, notes and total labels against page render. Use text records for complex tables rather than losing relationships.
6. **Figures**: Preserve meaningful captions and readable values. When the diagram's structure cannot be represented accurately, include a source-page review flag, not invented relationships.
7. **Reading order**: Inspect at least one example of each unusual layout (two columns, sidebars, tables, right-to-left/multilingual, rotated page). Use image render as authority.
8. **Scans/OCR**: Identify pages with little/no selectable text, test readability visually, avoid unverified OCR. Explicitly note unreadable passages.
9. **Markdown validity**: Valid UTF-8; heading order coherent; pipe tables use consistent columns; fenced code and math not truncated; page markers adjacent to source blocks.
10. **No silent summarization**: Complete mode does not compress substantive passages into short bullets. Focused mode doesn't strip a relevant caveat simply to reduce length.
11. **Delivery**: Actual `.md` file present and nonempty; named source-stem_reference.md unless override; no automatic Drive/Project modification, no PDF deletion, no unsupported compression percentage.
12. **High-stakes**: Remind the user that the PDF remains authoritative for legal/medical/financial/regulatory use and record any relevant ambiguities.
