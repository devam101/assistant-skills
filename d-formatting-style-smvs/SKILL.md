---
name: d-formatting-style-smvs
description: "Apply the Formatting Style SMVS document system derived from SSP Growth & Support V7. Use for SMVS policies, reports, proposals, frameworks, manuals, leadership-review documents, handouts, and other print-oriented DOCX/PDF/Google Docs when the user asks for Formatting Style SMVS, SMVS formatting, Support and Growth formatting, or the SSP Growth & Support V7 visual pattern. Preserve Hind Vadodara, justified Gujarati-first prose, blue hierarchy, structured light-blue tables, compact headers/footers, and content-aware layout while dynamically adapting tables, images, density, widths, alignment, and pagination to the actual material."
---

# Formatting Style SMVS

## Objective

Format SMVS documents using the visual system of **SSP Growth & Support V7** without treating that document as a rigid template. Keep the recognizable typography, blue hierarchy, table language, page setup, and print quality, but let the content determine the final layout.

Read [references/style-system.md](references/style-system.md) before applying the style.

## Priority Order

1. Follow explicit instructions for the current artifact.
2. Preserve intentional wording, content hierarchy, images, diagrams, and source structure unless the user asks to restructure them.
3. Apply any task-specific preferences such as page size, density, bilingual treatment, image prominence, table needs, or print constraints.
4. Apply the SMVS defaults from `references/style-system.md` to all unspecified elements.
5. Adjust locally whenever a rigid rule would cause poor readability, awkward wrapping, distorted images, excessive page count, clipped content, or weak visual hierarchy.

## Content-First Layout

Classify each section before formatting it.

### Prefer prose for

- concepts, rationale, principles, introductions, explanations, and narrative;
- material where sentence flow matters more than comparison;
- long explanatory content that would become cramped inside table cells.

### Prefer tables for

- repeated fields across people, roles, tiers, categories, stages, options, or conditions;
- comparison, matrix, schedule, responsibility, scoring, status, exception, or eligibility content;
- structured policy rules that become easier to scan by row and column.

Do not convert prose into tables merely because the reference document contains many tables.

### Prefer lists/framework blocks for

- sequential steps;
- short parallel items;
- checklists, action points, or compact implementation guidance;
- content where a grid would add unnecessary visual weight.

### Prefer images/diagrams for

- material already supplied as a visual;
- charts, screenshots, process diagrams, conceptual models, or illustrations that materially improve comprehension;
- cases where a visual communicates relationships more clearly than prose.

## Dynamic Table Rules

- Derive column widths from semantic importance and expected text length; do not default to equal columns.
- Give long narrative/explanation columns more width and compact fields such as codes, dates, scores, status, or yes/no values less width.
- Use the standard SMVS table size first; use the compact exception only when necessary.
- Widen columns or increase row height before reducing font size.
- Center compact labels, numbers, dates, scores, statuses, and short headings.
- Start-align longer explanatory cells. Justify only wide paragraph-like cells where word spacing remains natural.
- Vertically center short cells; top-align long narrative cells when it improves scanning.
- Repeat header rows across pages when the target format supports it.
- Avoid splitting one logical record across pages where practical.
- Keep grid lines thin and consistent.
- Use the SMVS light-blue fills and dark-blue text hierarchy from the reference system.
- Use stronger/darker table treatments only when the content genuinely needs a primary emphasis band or the user requests it.

## Dynamic Image Rules

- Preserve the original aspect ratio; never stretch an image to imitate the reference.
- Use near-full-width placement for detailed diagrams, screenshots, and charts.
- Use side-by-side visuals only when both remain readable at the reduced width.
- Keep captions compact and subordinate to body text.
- Allow local spacing, table width, and page-flow changes around images.
- If an image would force an adjacent table or prose column to become cramped, place the image above or below instead.
- Do not force body text to remain justified in narrow text areas created by images; switch to start alignment where that reads better.

## Adaptive Density

Use the V7 typography as the baseline, not as a fixed page-count target.

- Keep normal body prose at the SMVS body size.
- Keep standard tables at the SMVS table size.
- Use the compact-table exception only for genuinely dense matrices/reference tables.
- Reduce avoidable blank space before reducing readable text size.
- Allow dense policy/reference tables to be more compact than explanatory prose pages.
- Avoid shrinking an entire document merely to save pages.

## Header and Footer Logic

- Use a blank first-page header/footer for a title or cover-style opening.
- On later pages, derive a concise running header from the current document title or subject.
- Right-align the running header and page-number footer.
- Use the spaced page-number treatment `P a g e | <page number>`.
- Never copy `SSP Growth & Support System` into unrelated documents; adapt the header to the current artifact.

## Language and Typography

- Use Hind Vadodara as the primary typeface for Gujarati-first documents and mixed Gujarati/English material where it remains legible.
- Keep necessary English terms, abbreviations, codes, and technical labels when translation would reduce clarity.
- Justify normal body prose by default.
- Do not justify headings, captions, short labels, narrow table cells, or other elements where justification harms readability.
- Preserve meaningful bold emphasis but avoid decorative overuse of bold.

## Artifact Workflow

When producing a DOCX, PDF, Google Doc, or comparable formatted artifact:

1. Inspect the source content and identify hierarchy, tables, images, and repeated structures.
2. Apply the content-first decisions above.
3. Apply the exact SMVS visual defaults from the reference file.
4. Render/preview the finished artifact when the available document tool supports it.
5. Correct awkward page breaks, stranded headings, narrow columns, image distortion, table overflow, inconsistent spacing, or header/footer defects before delivery.

If the target format cannot use Hind Vadodara, use a Gujarati-capable fallback only when necessary and state the limitation. Never bundle, expose, or share font files.

## Quality Gate

Before delivery, verify that:

- the hierarchy is immediately understandable;
- Gujarati-first body text is readable and justified where appropriate;
- tables are used for semantic structure rather than decoration;
- column widths match the actual content;
- no dense table is needlessly over-compressed;
- images are undistorted and legible;
- headings are not stranded at page bottoms;
- tables and images stay inside page margins;
- the first-page and later-page header/footer behavior is correct;
- the whole document still reads as one coherent SMVS visual system even when individual sections use different layouts.
