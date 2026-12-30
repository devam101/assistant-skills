# Formatting Style SMVS — Reference System

This specification captures the reusable visual rules observed in **SSP Growth & Support V7**. Use these as defaults, not as immutable constraints.

## Page Setup

- Page: A4 portrait, approximately 595.28 × 841.89 pt.
- Margins: 36 pt (0.5 in) on all sides.
- Header/footer distance: approximately 28.1 pt.
- First page: separate blank header and footer when used as the title/opening page.
- Later pages: compact contextual header and page-number footer.

## Primary Palette

- Primary dark blue: approximately `#1F4E79`.
- Primary light-blue table fill: approximately `#D9EAF7`.
- Secondary light-blue fill: approximately `#EAF1FB`.
- Secondary text: restrained dark/medium grey where needed.
- Default page background: white.

Use color sparingly so the document remains professional and printable.

## Typography

Primary font: `Hind Vadodara`.

| Element | Default treatment |
|---|---|
| Main document title | 22 pt, bold, centered, dark blue |
| Index/major opening label | about 18 pt, centered, dark blue |
| Heading 1 | 16 pt, bold, dark blue |
| Heading 2 | 14 pt, bold, dark blue |
| Heading 3 | about 13 pt, bold, dark blue |
| Normal body | 13 pt, regular, justified |
| Standard table text | 12 pt |
| Dense table exception | 11.5 pt only when needed |
| Running header | about 10 pt, right-aligned |
| Footer/page number | about 10 pt, right-aligned |

Normal body line spacing is approximately 106% with roughly 4 pt below paragraphs. Treat these spacing values as baseline guidance; vary them locally for readability.

## Heading Behavior

- Use decimal numbering when the source content has a numbered hierarchy.
- Keep headings visually connected to the first following paragraph/table.
- Avoid placing a heading alone at the bottom of a page.
- Use dark blue rather than oversized typography to create hierarchy.
- Do not center every heading. Normal section headings may remain start-aligned unless a specific opening/title treatment calls for centering.

## Body Paragraphs

- Use 13 pt Hind Vadodara.
- Justify normal-width prose.
- Use consistent paragraph spacing.
- Keep paragraph blocks compact rather than airy.
- Switch from justified to start-aligned when the available line width is narrow, such as beside an image or inside a narrow table cell.

## Tables

The V7 source uses many structured tables with thin borders and light-blue hierarchy.

- Standard table text: 12 pt.
- Compact exception: 11.5 pt.
- Typical border thickness: about 0.875 pt.
- Use light-blue cells for headers, category labels, or structural anchors.
- Use dark-blue bold text on important header/label cells.
- Keep body cells predominantly white unless secondary grouping benefits from a lighter blue fill.
- Center compact values and labels; start-align descriptive content.
- Use content-aware column widths rather than equal-width columns.
- Preserve enough cell padding for readability.

Do not assume every table needs a fully dark-blue header row; the source system relies heavily on light-blue structural fills with blue text.

## Header and Footer

Later-page running header:
- right-aligned;
- Hind Vadodara;
- approximately 10 pt;
- short document-specific subject text.

Footer:
- right-aligned;
- approximately 10 pt;
- format as `P a g e | <page number>`.

Suppress both on the first page when it is a distinct cover/title page.

## Adaptation Rules

The following are intentionally dynamic:

- table count and placement;
- number of columns;
- column widths;
- row heights;
- start vs center vs justified alignment inside cells;
- page breaks;
- image width and position;
- spacing around diagrams;
- whether content is prose, list, table, or visual;
- whether a section needs a new page.

The source document defines the visual language; the current content defines the layout.
