# Adaptive typography and page-layout specification

## Defaults (overridden by explicit user instructions)

| Element | Default recommendation |
| --- | --- |
| Main body and explanatory prose | **12 pt**, highly legible script-appropriate font; line spacing approx. 1.12-1.22 |
| Lists, callouts, captions, examples | **12 pt**; compact paragraph space, left-aligned or natural script-aligned |
| All table headers and cells | **12 pt**, regardless of number of columns or row count |
| Main title | 20-24 pt, restrained bold, suitable for print |
| Major section heading | 16-18 pt, use semantic Heading 1 |
| Subsection heading | 13-15 pt, semantic Heading 2/3 and keep with following content |
| Footnotes and bibliography notes | Aim for 12 pt when they are part of the reading body; use user-specified exceptions for legal publishing conventions |
| Headers/footers/page numbers | 9-10 pt permitted for purely peripheral running metadata |
| Page size | Preserve original orientation and page dimensions unless changing improves a particular spread/table or user specifies |
| Margins | Typically 0.7-0.9 in portrait, adapted to page size and binding needs |
| Color | Restrained navy/charcoal/teal/gray, accessible contrast; preserve branded colors when requested |

**Never shrink table text below 12 pt to force a fixed page count.** Longer pagination is preferable to unreadable text. When page count grows excessively, improve row structure, shorten repeated wording without losing meaning, and optimize white space instead.

## Structure and hierarchy

- Use actual Word Heading 1/2/3 styles, not only direct-font simulated headings. Maintain original numbering where section references depend on it.
- Where a full document is long enough, create or update a linked Table of Contents. Rebuild page numbers/fields as needed.
- Give each major part an overview of 3-5 prioritized takeaways with short explanatory text; for shorter sections, a single takeaway line suffices.
- Keep chapter opening and heading blocks with the content that follows; avoid headings stranded at page bottoms.
- Limit nesting depth where possible. Headings are not decorative; they must represent conceptual progression.

## Table geometry and row flow

1. Classify each column by **data role**, not just current heading length: tiny marker, short category, numeric/score, label, moderate explanation, or long narrative.
2. Assign deliberately asymmetric widths and inspect all row values. Illustrative starting proportions only (adjust after render):
   - `ID | Description` -> `10-15% | 85-90%`.
   - `Code | Short label | Explanation` -> `10-15% | 20-30% | 55-70%`.
   - `Date | Owner | Summary | Detail` -> `14% | 18% | 28% | 40%`, adjusted for data.
   - For a 6-column matrix, evaluate whether a visual chart + two smaller tables is clearer; do not force unreadable 12-pt text into a portrait grid.
3. Check longest *unbreakable* values (codes, IDs, URLs), repeated word lengths, and long headers; wrap headers at natural word boundaries or use concise equivalent captions where safe.
4. Let rows expand naturally; do not set fixed heights that clip text. Use readable cell margins: around 0.07-0.12 inches vertical and 0.08-0.13 inches horizontal as a starting point.
5. Vertically center short cells; center short quantities and IDs, left-align narrative text, and align decimals consistently.
6. Repeat first-row headers on multi-page tables; apply meaningful continuation cues when a logical table spans pages.
7. Avoid splitting a short table row across pages. Permit tall rows to flow if they truly require more than one page; don't force a large blank gap to preserve each row's integrity.
8. Eliminate accidental empty columns, duplicated header rows caused by conversion, and overly wide "one-letter" columns.
9. Prefer a figure and an editable source table over a minuscule six-column presentation table when both cannot fit at 12 pt.

## Figures and callouts

- Restrict accent fills to selected headings, table header bands, key evidence notes, and important warnings. Avoid excessive color-filled "summary boxes" and decorative badges.
- Preserve figure quality; avoid images that blur when printed at full width. Charts/diagrams need aligned labels and captions.
- In a normal page sequence, use a natural mix of body text, concise lists, comparison tables, and figures. A page without a figure is fine if a figure adds no information.
- Check figure/caption adjacency and footnote/citation placement after every reflow.

## Language and accessibility

- Choose a Unicode-compatible font for each script, including Gujarati and other non-Latin content. Do not bundle or share font files.
- Avoid text embedded within images when a semantic editable Word table/diagram can express the same content reliably.
- Add descriptive alt text to important figures. Use actual document language settings where practical, readable link text, repeated table headers, and sufficient contrast.
- Don't rely only on red/green to signal status; add labels and glyphs when needed.
