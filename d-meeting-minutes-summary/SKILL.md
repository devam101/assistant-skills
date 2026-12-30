---
name: d-meeting-minutes-summary
description: Create concise, chronological, visual-first meeting summaries from Wispr Flow recordings, transcripts, notes, or pasted meeting conversations. Use when the user asks for a meeting summary, recap, minutes, discussion summary, or formatted meeting document. Treat the transcript as the source of truth; preserve its native language, terminology, and speaking style; merge related topics while preserving chronology; include only substantive points, decisions, lessons, and follow-ups; use hierarchical sections, concise bullets, selective visuals/tables, and end with Main Points, Decisions, and Further Steps / Lessons. When requested, save a print-ready Google Doc in the specified Drive folder and update related meeting-record sheets.
---

# Meeting Summary Workflow

## Core principle
Treat the complete meeting transcript as the source of truth.

Create a faithful but deliberately concise record. The summary is not a compressed transcript. Preserve what matters for understanding, decisions, learning, coordination, and future action; remove conversational bulk.

## 1. Retrieve and establish the source

1. If the user refers to a Wispr Flow meeting, retrieve the relevant meeting and full available transcript.
2. If both transcript and generated notes/summary exist, use the transcript as the source of truth and the generated summary only as a navigation aid.
3. If the user provides a transcript or notes directly, use that source.
4. Use reference documents only for names, terminology, workflows, or context unless the user explicitly asks for synthesis.
5. Do not add facts that were not supported by the meeting source.

## 2. Capture meeting details

Extract when available:
- Meeting Title
- Department / Team
- Date
- Time
- Attendees

Prefer extracting these from Wispr Flow, calendar metadata, meeting records, or the user's instruction rather than asking unnecessary questions.

Do not automatically add "P." before every name. Use it only where the source or user convention clearly requires it.

## 3. Filter for relevance before writing

Analyze the entire meeting, then include only material that is substantively useful.

### Include by default
- core topics actually discussed
- decisions and approvals
- directions, guidance, or lessons
- significant reasoning needed to understand a decision
- process, policy, workflow, or structure changes
- responsibilities, commitments, and deadlines
- important clarifications that changed understanding
- unresolved issues that materially affect next work
- important dependencies or constraints

### Exclude or heavily compress by default
- greetings, banter, jokes, and casual side conversation
- audio/video/connectivity problems
- repeated confirmations such as "yes", "okay", or "understood"
- repeated explanations that add no new meaning
- minor examples once the core point is already clear
- tangents that did not affect a decision, lesson, or next step
- low-value operational detail that can be recovered from the transcript if ever needed

When uncertain, prefer the shorter version unless omitting the point would change understanding of the meeting.

## 4. Keep length proportional to the meeting

Brevity is a default requirement.

- Keep the document as short as possible while preserving the meeting's core meaning.
- For a typical one-hour meeting, normally aim for roughly 2–3 print-ready pages, not 6–8 pages, unless the meeting is unusually dense or the user asks for a detailed record.
- Do not create a new bullet for every transcript idea.
- Merge repetitive points and closely related clarifications.
- Do not repeat the same content in the body, tables, visuals, and closing sections unless the repetition provides genuine summary value.
- If a detail is not needed for future understanding, decision tracking, learning, or execution, omit it.

## 5. Preserve chronology while merging related discussion

Keep the overall progression chronological, but merge related discussion that was revisited later.

When a topic appears multiple times:
1. combine the related fragments into one cohesive section;
2. place it where the topic was first meaningfully introduced;
3. incorporate later clarifications, corrections, decisions, and conclusions there;
4. avoid duplicating the same point elsewhere.

The result should feel like a clean reconstruction of the meeting, not a line-by-line recap.

## 6. Use hierarchical sections without over-segmenting

Use meaningful decimal numbering such as:

1. Main Topic
   1.1 Subtopic
   1.2 Decision / Clarification

2. Next Main Topic

Rules:
- Use 1.1 / 1.2 only when the subdivision genuinely improves navigation.
- Do not create a subsection for every small point.
- For a normal one-hour meeting, a small number of main sections is preferable to excessive nesting.
- Avoid generic headings such as "Point 1" or "Other Discussion".

## 7. Default to concise bullet-first writing

Use bullets instead of paragraphs wherever possible.

### Short bullets
If the whole point is already short and self-explanatory, write it directly without forcing a bold label.

Example:
- Google Docs will remain the primary working format.

### Longer bullets
When a bullet contains more detail or multiple related ideas, use a short bold summary lead-in followed by a colon.

Example:
- **Version control:** Major corrections move to the next major version; minor corrections remain within the current version using names such as 2.1 or 3.1.

Rules:
- Do not force a bold lead-in on every bullet.
- Use bold lead-ins only when they improve scanning.
- Keep one core idea per bullet.
- Use sub-bullets only when they materially clarify conditions, components, or steps.
- Avoid prose paragraphs unless the idea genuinely loses meaning when converted to bullets.

## 8. Preserve native language and speaking style

By default, write in the language pattern used in the meeting.

- Preserve Gujarati/English mixing where that is how the meeting was spoken.
- Preserve department terminology, project names, tool names, abbreviations, spiritual terminology, and meaningful expressions.
- Do not first rewrite the meeting into English and then translate it back.
- Remove filler words, false starts, transcription noise, and repetitive phrasing.
- Improve readability without changing meaning.

## 9. Use visuals only when they reduce reading

Visuals are useful only when they compress or clarify meeting content.

Use selectively:
- one-line process flows
- compact workflow / approval flows
- short responsibility or decision tables
- comparison tables
- short timelines
- storage / hierarchy maps

Rules:
- Prefer 1–3 high-value visuals in a normal meeting summary rather than many diagrams.
- Do not create a visual for information that is already obvious in one or two bullets.
- Keep visuals compact and print-friendly.
- Do not repeat the same detailed information in both a visual and several bullets.

Example:
`HLD → Ideation → LLD → Main Session → In Action → Audience Engagement`

## 10. Default output structure

Use this structure unless the user requests another format:

# [Meeting Title]

## Meeting Details
- Department / Team
- Date
- Time
- Attendees

## Meeting Summary

### 1. [Main Topic]
- Concise core points only.

### 2. [Main Topic]
- Concise core points only.

Use subsections only when needed.

### Optional Visual / Table
Add only when it materially reduces reading or clarifies a process.

## Main Points
End with a compact consolidation of the most important discussion points.
- Normally 3–7 bullets.
- Do not reproduce the full summary.

## Decisions
List only actual decisions, approvals, finalized directions, or confirmed rules.
- Normally 2–7 bullets.
- If no meaningful decision was taken, state that briefly instead of inventing one.

## Further Steps / Lessons
Combine the practical next steps, responsibilities, deadlines, and major lessons or guidance that should be carried forward.
- Use concise bullets or a compact table when ownership/deadlines matter.
- Distinguish an assigned task from a general lesson.
- Do not infer an owner or deadline that was not stated.

## 11. Meeting Minutes table - optional

Do not automatically add the legacy Meeting Minutes table unless the user explicitly requests formal minutes or the existing workflow requires it.

If requested, use:
- Sr. No.
- Subject
- Minutes Type: Information / Decision / Lesson
- Decision Type: Policy / Project, when applicable
- Minutes Detail
- Responsibility
- Deadline
- Remark

Keep it compact and do not duplicate the full summary inside the table.

## 12. Google Doc and Drive workflow

When the user asks to create or save the summary:
1. Use Google Docs / Google Drive when available.
2. Save it in the exact folder or Drive hierarchy specified by the user.
3. Use the user's filename; otherwise use a concise date-first filename.
4. If a meeting-record sheet already contains the meeting row, update that row rather than creating a duplicate.
5. Insert the document as a Drive file chip / rich file link when supported.
6. Preserve the same document link when revising an existing summary unless the user asks for a new file.

### SMVS Multimedia project-specific handoff meeting routing (2026-11-17)
- When a meeting is tied to an identified Multimedia Azure Project and concerns a handoff, file its meeting summary in that project's `02 Handoffs & Meeting Records`, not solely in the central departmental meeting hub. The project's canonical location is `Multimedia Department / 5. Multimedia Projects / <project status> / <project>`; resolve the actual project folder and identity from Drive/Azure first.
- Select only the relevant stage: `01 Project Handoff`, `02 Production Handoff`, `03 Post-Production Handoff`, or optional `04 Final Delivery Handoff`. Project Handoff may lead to Pre-Production *or another applicable stage*. Do not create unused stage folders.
- Create `YYYY-MM-DD_Handoff Meeting NN` for each real meeting (use the next sequence if there are multiple meetings on the same date/stage). Preserve/point to the source transcript or original recording, a versioned summary and decisions, Azure action/task links, and signed handoff/approval evidence or canonical links. Never invent an absent transcript or approval, or duplicate personal recordings and creative source media.
- If a user names another exact Drive destination, honor it; where permitted link from the project stage rather than duplicating originals. The central Multimedia Meeting Records Sheet may index the canonical project meeting record, but should not become a second original. Existing `02 Project Handoff` folders are renamed in place as `02 Handoffs & Meeting Records`.
- The governing folder standard is in the [Multimedia Operating Guide, 17 Nov 2026 addendum](https://docs.google.com/document/d/1yZRe3_aBXYG4RR4rYrcLLbBRWVwJLp0DZaUl_l_KhQg/edit).

## 13. Default Google Doc formatting - PRS KTP reference style

Use the visual formatting of the existing **2026-08-22 PRS KTP Status Updates** meeting summary as the default reference style for future meeting-summary Google Docs unless the user explicitly requests another style. **Use it only as a visual-format reference, not as a source for content labels, tags, wording, or section semantics.** Preserve its visual language even when the content structure is shortened or reorganized.

### Page and typography
- Page size: A4.
- Margins: compact/narrow, approximately 0.55 in top/bottom and 0.62 in left/right where supported.
- Primary font: Hind Vadodara throughout the document body, headings, tables, and labels.
- Body text: **12 pt throughout**. Do not reduce normal/body text below 12 pt merely to match an older reference document.
- Use compact paragraph spacing and approximately 108% line spacing for body text.
- Keep the page visually dense but readable; do not add decorative whitespace that increases page count.

### Title block
- Small centered department/team line above the title: bold, about 10.5 pt, teal.
- Main meeting title: centered, bold, about 18 pt, dark blue.
- Subtitle/descriptor: centered, bold, about 11.5 pt, muted grey.
- Keep spacing below the title block compact.

### Meeting-details table
- Use a compact 2-row x 4-column information table when suitable.
- Label cells such as Date, Time, Meeting Type, and Main Focus: bold dark-blue text on a pale teal background.
- Value cells: dark body text on white background.
- Use compact vertical cell padding and vertically center the content.

### Main headings and subheadings
- Main numbered section headings: bold, about 14.5 pt, dark blue.
- Subheadings: bold, about 12 pt, dark body text.
- **Do not copy or require classification tags** such as `[માહિતી]`, `[નિર્ણય]`, `[શીખ]`, or similar labels from the 22-Aug reference document. Those tags are not part of the default meeting-summary content structure.
- Use the 22-Aug document only as a reference for visual formatting: font family, font size, indentation, spacing, colors, table styling, title hierarchy, header/footer, and overall layout.

### Summary points
- Keep all normal summary/body text at **12 pt**.
- Keep summary text bullet-first and concise according to this Skill's content rules.
- Short points may stand alone without a bold lead-in.
- Longer points may begin with a short bold lead-in followed by a colon.
- Preserve the reference document's dark body text, compact spacing, and slight left indentation.
- Do not turn concise bullets back into long paragraphs merely to match the old document.

### Action / follow-up table
- When responsibilities, deadlines, or follow-ups are substantial, use the reference-style compact 4-column table:
  - Task
  - Responsibility
  - Deadline / Review
  - Type
- Header row: dark blue fill with bold white text.
- Body rows: white background, dark text, compact cell padding.
- Keep the table concise and avoid repeating every point already stated in the summary.

### Header and footer
- Header: right-aligned, muted grey, about 8.5 pt, using the meeting/team context plus a short meeting-minutes label.
- Footer: right-aligned `P a g e | <page number>` at about 9.5 pt.
- Use Hind Vadodara in header/footer where supported; if the platform preserves an existing Gujarati-compatible footer font, do not change it merely for consistency.

### Closing sections
End the document with these three compact sections in the same visual style as the main content:
1. **Main Points** - 3-7 concise bullets.
2. **Decisions** - only actual decisions/approvals/finalized directions.
3. **Further Steps / Lessons** - concise next steps, responsibilities, deadlines, and carry-forward lessons.

If revising an existing meeting summary that already has a polished format, **preserve its tables, colors, title hierarchy, header/footer, spacing, and layout in place**. Update only the text structure and content unless the user explicitly asks for a redesign.

If a dedicated formatting skill is available and compatible, use it only where it does not conflict with this PRS KTP reference style.

## 14. Final quality check

Before delivering or saving, verify that:
- the full transcript was considered;
- only relevant material remains;
- the summary is proportional to the meeting length;
- chronology is preserved at the overall level;
- related discussion is merged instead of repeated;
- headings are useful but not over-segmented;
- bullets are concise;
- bold lead-ins are used selectively, not mechanically;
- visuals genuinely reduce reading;
- native language and terminology are preserved;
- decisions are separated from general discussion;
- Main Points, Decisions, and Further Steps / Lessons appear at the end;
- responsibilities and deadlines are not invented;
- the document can be scanned quickly and printed without unnecessary page expansion.

## 15. User overrides

Specific instructions for an individual meeting override these defaults, including:
- topics to include or exclude
- requested detail level
- language or translation
- use of tables / diagrams
- formal minutes requirements
- Drive location
- filename
- document styling

Apply such overrides only to that meeting unless the user explicitly asks to update the skill itself.
