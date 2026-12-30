---
name: d-visual-formatting
description: "Visually restructure and professionally reformat dense DOCX, PDF, and Google Docs documents into accessible, editable Word editions (optionally PDF) without losing unique facts, findings, evidence, citations, methods, tables, or qualifiers. Use when asked to improve document readability, polish formatting, make a document visual-first, condense paragraphs into meaningful bullet sections, optimize table widths, add appropriate charts/diagrams, improve knowledge retention, or convert research, training manuals, reports, policies, and other long documents into clear visual-first reading formats. This is a Shared skill for D, T, and R; do not transfer personal context between them."
---

# D-visual-formatting

**Shared scope: D, T, and R.** This skill is a generic visual document refiner, not a personal writing style or an organization-specific template. Never borrow one person's personal preferences, files, goals, or context for another. If identity-specific information is necessary and not explicit, ask "Are you D, T, or R?"; otherwise proceed with content-only defaults.

## Outcome and non-negotiables

Turn a long document into an **easier-to-grasp, visual-first, professionally edited document** with an editable `.docx` as the standard deliverable; add a PDF only when requested. Preserve the original meaning, unique findings, evidence, detailed research, numeric values and units, methods, cited sources, uncertainty, dissenting interpretations, and essential examples. Do not change an assertion's certainty by shortening it. Make the text *easier to understand, not scientifically weaker*.

**Default mode = Visual-First Restructuring.** Rewrite and reorganize dense prose into meaningful headings, subheadings, concise bullets with short explanations, section summaries, comparison tables, diagrams, or charts. Retain all unique substantive points, not necessarily every original sentence. Avoid stripping nuance, flattening contrasts, or reducing a detailed study to an executive summary.

**Default typography = 12 pt** for all main-body prose, bullets, captions, callouts, table headers, and table cells. Use larger type for titles/headings. Do not solve a crowded layout by shrinking body or table text. Running page numbers and peripheral document furniture may be smaller if they remain legible. Honor an explicit user's different rule over this default.

Do the requested formatting work **immediately** when asked to improve/refine a document. Only analyze and propose changes without editing when the user explicitly requests an assessment first. Ask only for essential missing input or blocked permissions. Avoid creating decorative figures just to hit a quantity target.

## Execution workflow

1. **Receive and inspect.** Identify the source (`.docx`, `.pdf`, or Google Docs), current ownership, editable destination, language, document archetype, page geometry, section hierarchy, styles, columns, tables, images, charts, links, footnotes, citations, appendices, and worksheets. Inspect rendered source pages as well as text; look for clipping, repetitive prose, cramped tables, awkward pagination, and chapters that need learning aids. For lengthy files, create a section-by-section inventory before editing. Read [source-workflows.md](references/source-workflows.md) for source-specific routing.
2. **Lock informational fidelity.** Make an internal content ledger per section: findings, subclaims, key definitions, methods, dataset/sample details, counts, dates, percentages, units, quotes, uncertainty/confidence limits, competing explanations, citations/links, and audit artifacts. Decide where each item will survive in the revised edition. Treat raw-response instruments, policy clauses, legal text, quotations, research references, and source-data tables as loss-intolerant. Read [content-preservation.md](references/content-preservation.md).
3. **Design the reader journey.** Retain recognizably related sections and original numbering where possible. For each meaningful part, use a concise "At a glance" synthesis (normally 3-5 strong bullets); reorganize the rest into scannable subheadings and bullet-first explanations. Preserve the research argument and supporting details underneath. Avoid turning every sentence into a bullet; retain prose when reasoning must be sequential or qualified.
4. **Replace high-friction text with appropriate visuals.** Identify what a figure clarifies better than text: proportions, distributions, comparisons, hierarchy, phases, sequence, decisions, dependencies, or mechanisms. Create charts only from traceable real values; never manufacture quantitative data from qualitative writing. Use accompanying brief descriptions, proper labels/captions, and source notes; keep supporting source data accessible. Consult [visual-mapping.md](references/visual-mapping.md). At least consider one meaningful visual per substantive conceptual part, but omit if none improves comprehension.
5. **Typeset and optimize.** Apply consistent heading styles and 12 pt body/table typography. Optimize column widths based on actual row contents: compact ID/single-letter/date/number columns, generous explanation columns. Permit line wrap and natural row growth; avoid fixed row heights, cramped cells, orphan headings, visual splits, and oversized blank areas. Preserve a distinctive source style if it is intentionally branded and not in conflict with user instructions. Read [layout-spec.md](references/layout-spec.md).
6. **Validate and repair.** Use `scripts/qa_docx.py` for structural and typography checks on the output. Compare the output against the information ledger and original for lost numeric values, footnotes, citations, equations, images, tables, referenced links, and crucial caveats; scripts provide *warnings*, not proof of semantic fidelity. Render **the entire final DOCX** to page images, inspect at actual reading size (including dense tables and page boundaries), correct all visible issues, rerender, and verify again. Optional PDF must render cleanly and agree with Word. See [verification.md](references/verification.md).
7. **Deliver and report.** Save/replace the original file **only when the selected file platform actually grants permission and offers a safe exact-target update**. Do not infer ownership from an attachment or overwrite a different file. For uploaded or PDF sources where in-place edits are impossible, deliver the editable `.docx` and explain the limitation briefly. When a Google Doc can be safely updated in place, preserve its existing ID/location and do so; otherwise leave the original untouched and deliver the DOCX rather than silently making a replacement. Only claim an update, export, or QA result after verifying it. Deliver the DOCX link, and a PDF link only if requested, with a short description of substantive changes and any limitations.

## Three reading layers

- **Layer 1: Fast comprehension.** Overview/"At a glance" (3-5 key bullets with why each matters), key-term definitions, and one clear diagram when useful.
- **Layer 2: Working understanding.** Brief explanations, concrete examples, comparison tables, conditions, steps, decision rules, implications, and limitations.
- **Layer 3: Traceable depth.** Detailed methods, proofs, data, citations, source tables, audit trails, nuanced discussion, and optional appendices. Do not dump untouched original chapters into appendices just to claim preservation; reposition detail thoughtfully.

## Choice rules and anti-patterns

- **Text versus visual:** Use a visual where it reveals relationships or reduces cognitive load. Keep original text when the actual language/logic matters. A table is not automatically better than a paragraph; a chart is not automatically better than a table.
- **Statistical discipline:** Preserve base rates, denominators, period, units, uncertainty, group definitions, and the distinction between descriptive scores and validated measurements. Show honest axes and do not imply causality or precision that was not in the source.
- **Formatting discipline:** Never apply equal-width columns indiscriminately, fixed row heights that clip content, 7-10 pt table text, excessive iconography, rainbow color coding, huge title pages, or page-count targets that override legibility.
- **Editing discipline:** Do not invent research, delete counterarguments, remove references, rewrite protected quotations as assertions, fabricate charts, edit raw audit records, or silently change numeric formatting in a way that alters meaning.
- **Multi-language discipline:** Preserve original script and specialist typography. Do not replace Gujarati or other language-specific fonts with glyph-incompatible fonts. If both this skill and a more specific user-selected formatting style are in play, honor the user's explicit standard and retain the visual-first restructuring behavior where compatible.
- **Editable output:** Surrounding document structure and text must remain editable. When native editable figures cannot be reliably produced, embed high-resolution accessible figures **with their underlying data in editable tables**; be transparent that those illustrations are image objects, not editable chart primitives.
- **Fallbacks:** If processing a protected PDF or unsupported Google Docs structure prevents full-fidelity transformation, do not pretend success; disclose precisely what was retained, what may need manual review, and how the deliverable differs.

## Supporting files

- [Source and update workflows](references/source-workflows.md): Word/PDF/Google Docs routing and original-update safeguards.
- [Fidelity and summary rules](references/content-preservation.md): section inventory, summary patterns, numeric and citation retention.
- [Visual choice library](references/visual-mapping.md): charts, decision trees, comparisons, flowcharts, visual integrity rules.
- [Layout specification](references/layout-spec.md): 12 pt hierarchy, responsive tables, pagination, color, accessibility.
- [Verification protocol](references/verification.md): render-and-review gate, comparison checks, CLI QA, delivery criteria.
- `scripts/qa_docx.py`: read-only DOCX font/style/table/citation/numeric audit; accepts optional `--source` for comparison. Run it on any updated DOCX before delivery.
