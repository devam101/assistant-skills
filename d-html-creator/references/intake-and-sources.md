# Intake, multimodal sources and evidence

## Brief: resolve high-impact uncertainty once

Before producing the artifact, extract whatever is already known. Ask questions only if answers would change substantive output and are not available from the conversation. When several independent choices remain, a concise set is acceptable; if the requested artifact can be built with safe defaults, proceed.

Possible questions (select only relevant ones):
1. **Audience and purpose:** Who will view this? Present live, scroll independently, read for training, or analyze data?
2. **Content authority:** Which files/links/records are official? Which facts can be public? Is there a date cutoff?
3. **Design:** Is there an existing visual reference, style keyword, palette, brand standard, or desired mood?
4. **Language:** Preserve original languages, translate English into Gujarati, use both, or localize only the UI? Is an approved Gujarati source/glossary supplied?
5. **Navigation:** Slides, chapter/section scrolling, interactive charts, deep-linked pages, or a mix?
6. **Delivery:** Single offline HTML, zipped site, source project, publishable site, or embedded app?

Do not show a lengthy form when a direct question suffices. Do not require choosing a named style if the user already gave one. User-defined inclusion/exclusion lists always override a generic checklist.

## Source extraction and applicable tools

| Input | Evidence to extract | Accuracy safeguards |
| --- | --- | --- |
| Pasted text, Markdown, notes | Statements, headings, constraints, intended emphasis | Preserve original nuance, repeated priorities and verbatim passages when requested |
| PDF or scanned document | Text, visible headings, tables, visual diagrams, page references | Render visual pages when needed; avoid blind OCR if text is available; note unreliable scans |
| DOC/DOCX, Google Docs | Paragraph structure, tables, images, editorial hierarchy, citations | Avoid flattening text in figures and text boxes; preserve normative wording |
| PPT/PPTX, Google Slides | Slide sequence, speaker notes, captions, diagrams, key visuals | Inspect actual slides to distinguish text, placeholders, decorative visuals and approved results |
| XLSX/Google Sheets/CSV | Measures, dimensions, units, date coverage, formulas, source grain | Audit duplicates, hidden rows, inconsistent totals, stale tabs, missing denominators |
| Images/screenshots | Actual text and layout, chart scale and visual meaning | Avoid hallucinating unreadable numbers; don't identify people from images |
| Audio/video | Relevant transcript, visual frames, order of events, speaker intent | State whether video was actually processed; do not treat transcript as proof of on-screen imagery |
| Connected records | Authoritative current statuses, decision logs, metrics, media links | Check access rights, timestamp, and source-of-truth; do not mistake a draft for approved work |
| Public web | Up-to-date product/service claims, current documentation, public sources | Verify date, credibility and relevance; cite externally derived claims |

Invoke relevant available format-specific skills/tools; don't assume every source type is readable in every environment. Use existing attachments before asking for them again. For a missing file, locate using connected file search when authorized; do not invent a path.

## Minimal source ledger (internal work product)

For non-trivial content, maintain a compact table in memory or a companion file:

| key | claim / asset | source | version/date | state | proposed treatment |
| --- | --- | --- | --- | --- | --- |
| kpi-1 | number + exact definition | report/sheet + range | as of YYYY-MM-DD | verified | show with label and footnote |
| media-1 | image or video | authorized file | approved/current | verified | embed with caption |
| process-1 | new workflow | latest meeting note | under review | proposed | mark proposed, do not imply adoption |
| open-1 | unverified number | rough notes | unknown | unresolved | omit/label pending verification |

The ledger must distinguish **source content** from **design interpretation**. User-provided values are not automatically current merely because they are in a document. For mixed source revisions, use the latest approved source, not the latest unapproved suggestion. Avoid copying private raw documents or internal document URLs into a shareable HTML without authorization.

## Data integrity rules

- Establish numerator and denominator, units, time window, population and what the metric represents.
- Never convert a task-completion ratio into project-delivery or quality approval.
- Never conflate actual work hours with billing/cost or effort efficiency without the relevant definitions.
- Make statuses unambiguous: completed, in progress, proposed, pilot, archived, not recorded, unknown.
- Explicitly label illustrative mockup values; exclude them from summaries of verified data.
- Keep source timestamps visible when comparing metrics taken on different days.
- Where meaningful, provide traceability (source panel, data footnotes, references, click-to-source) without exposing restricted links.
- Don't source unauthorized materials or silently publish confidential data; ask before public deployment/sharing.
