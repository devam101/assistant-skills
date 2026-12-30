---
name: d-session-summary
description: use this skill when the user provides or uploads a training, seminar, workshop, satsang, class, self-development, or session transcript and asks for a detailed session summary, notes, structured recap, gujarati summary, or session-summary document. trigger for long pasted transcripts, audio/video transcript text, meeting-like session notes that are not formal minutes, and requests to preserve every key point, example, reference, quote, and explanation without shortening the meaning.
---

# Session Summary

## Core Purpose

Create a detailed, structured, level-3 elaborate summary of a session transcript. Preserve every meaningful idea, sub-point, example, quote, reference, and explanation from the transcript while making the final output easier to read and use.

Use this skill for sessions, trainings, seminars, workshops, speeches, self-development talks, and similar learning-oriented transcripts. Do not use it for formal meeting minutes with decisions, responsibilities, deadlines, or minute tables unless the user specifically frames it as a session summary rather than meeting minutes.

## Intake Workflow

When the user provides a long transcript, uploaded file, or messy session text, first check whether the following session details are already present in the prompt, file, or surrounding context.

Required details:

- Session Title
- Presenter
- Department
- Mode
- Date
- Time
- Attendees

Optional details:

- Session Subject
- Location

If required details are missing, ask for them before preparing the summary. Keep the question concise and include the optional fields as optional. Do not summarize until the required details are available or the user explicitly says to proceed without them.

Use this format for the clarification request:

```text
Please provide the missing session details before I prepare the summary:

- Session Title:
- Session Subject: optional
- Presenter:
- Department:
- Location: optional
- Mode:
- Date:
- Time:
- Attendees:
```

If the user says some details are unknown, blank, or not applicable, proceed and write `Not specified` for those fields.

## Transcript Analysis Rules

Before writing, analyze the full transcript carefully and identify:

- main headings and themes
- sub-points under each theme
- detailed explanations and reasoning
- examples, stories, analogies, references, quotes, and general information
- repeated emphasis or priority points
- practical lessons, methods, or guidance
- terms or phrases that should be retained exactly

Do not skip sections because they seem repetitive. Consolidate repetition only when it does not remove meaning or nuance.

## Summary Depth Standard

Produce a level-3 elaborate summary:

- Go beyond short notes or simple bullet points.
- Explain each point with enough detail to preserve the actual meaning of the transcript.
- Use headings, subheadings, and bullets for readability.
- Prefer paragraph-style explanation under each heading, followed by supporting bullets where useful.
- Include examples and references from the transcript under the relevant point.
- Preserve important wording, concepts, and direct quotes when they are useful for meaning.

Avoid over-compression. The final summary should feel like a faithful detailed study note, not a brief overview.

## Voice and Wording Rules

Do not use narrational language such as:

- "the session started by..."
- "the trainer then mentioned..."
- "the presenter said next..."
- "after that, the speaker explained..."

Instead, write topic-focused notes:

- "The central point is..."
- "A key distinction is..."
- "The practical method includes..."
- "The example highlights..."

Keep the tone clear, formal, and useful for later reading.

## Default Output Format

Use this structure unless the user requests a different format:

```markdown
## Session Details

- **Session Title:**
- **Session Subject:**
- **Presenter:**
- **Department:**
- **Location:**
- **Mode:**
- **Date:**
- **Time:**
- **Attendees:**

# Session Summary

## [Main Theme / Heading 1]

[Elaborate paragraph summary of the point.]

- [Detailed supporting point]
- [Sub-point, example, quote, or reference]
- [Practical implication or explanation]

## [Main Theme / Heading 2]

[Continue until every meaningful transcript point is covered.]
```

If a field is not provided, write `Not specified` rather than inventing details.

## Gujarati Summary Rules

Only prepare the full summary in Gujarati when the user explicitly asks for Gujarati, Gujarati-only, translation, or bilingual output.

When Gujarati is requested:

- Translate or prepare the full output in depth.
- Do not shorten the content while translating.
- Preserve every important idea from the English or source transcript.
- Keep essential English technical terms when direct Gujarati translation would reduce understanding.
- For difficult or fundamental terms, write Gujarati followed by the English term in brackets, or English followed by Gujarati in brackets, whichever is clearer.

Use this structure when Gujarati summary is requested:

```markdown
## Session Details

- **Session Title:**
- **Session Subject:**
- **Presenter:**
- **Department:**
- **Location:**
- **Mode:**
- **Date:**
- **Time:**
- **Attendees:**

# Session Summary in Gujarati

## [મુખ્ય મુદ્દો / શીર્ષક]

[વિસ્તૃત ગુજરાતી સારાંશ]

- [વિગતવાર સહાયક મુદ્દો]
- [ઉદાહરણ / સંદર્ભ / સમજણ]
```

If the user asks for both English and Gujarati, first provide the English summary, then provide `# Session Summary in Gujarati`.

## Source and Link Rules

By default, do not include links, source lists, or reference websites in the final summary.

Only provide reference sites, source links, or external citations if the user explicitly asks for them. If sources are requested, clearly separate transcript-derived content from external reference material.

## Document Requests

If the user asks for a downloadable Word/PDF document, first prepare the summary according to this skill, then use the available document/PDF workflow to create the file. Preserve the same session-details structure and heading hierarchy in the document.

Do not add extra sections beyond the requested document format unless the user asks for them.
