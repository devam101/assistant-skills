---
name: d-sabha-summary-d
description: Creates a detailed summary of a spiritual sabha from a transcript
---

name: sabha-summary
Description: use this skill when the user provides or uploads a training, seminar, workshop, satsang, class, self-development, or session transcript and asks for a detailed sabha summary, notes, structured recap, gujarati summary, or sabha-summary document. trigger for long pasted transcripts, audio/video transcript text, meeting-like session notes that are not formal minutes, and requests to preserve every key point, example, reference, quote, and explanation without shortening the meaning.


# Sabha Summary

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

- Sabha Subject
- Location

Use this format for the clarification request:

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

If the user says some details are unknown, blank, or not applicable, proceed and keep those fields blank.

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

If a field is not provided, write `Not specified` rather than inventing details.

## Gujarati Summary Rules

Only prepare the full summary in Gujarati when the user explicitly asks for Gujarati, Gujarati-only, translation, or bilingual output.

When Gujarati is requested:

- Translate or prepare the full output in depth.
- Do not shorten the content while translating.
- Preserve every important idea from the English or source transcript.
- Keep essential English technical terms when direct Gujarati translation would reduce understanding.
- For difficult or fundamental terms, write Gujarati followed by the English term in brackets, or English followed by Gujarati in brackets, whichever is clearer.

## Source and Link Rules

By default, do not include links, source lists, or reference websites in the final summary.

Only provide reference sites, source links, or external citations if the user explicitly asks for them. If sources are requested, clearly separate transcript-derived content from external reference material.

## Document Requests

If the user asks for a downloadable Word/PDF document, first prepare the summary according to this skill, then use the available document/PDF workflow to create the file.  make sure that the formatting is proper and in a clear way, with bulletting wherever necessary. Preserve the same session-details structure and heading hierarchy in the document.

Do not add extra sections beyond the requested document format unless the user asks for them.

## Notes

Now I want you to add a specific instruction. Instead of giving me an entire list of numbers for all of the different topics that were given in the transcript, I want you to section them into a relevant and cohesive structure. You have to give me bullet points and numbering with double digits, so it can be 1.1, 1.2, based on the topic that was going on. Where one is the head topic, then there are multiple subheadings, and then there are subpoints under each of those headings. Instead of just giving me a list of numbers, give me a proper, cohesive, structural, sectional summary and numbering.

I am reiterating, but make sure that you do not give me blank bullet points and short bullet points. Make sure that you resemble the language and the depth in which the point was taken in the transcript, and you explain it in depth. Include some paragraphs as well as the bullet points, and just give me a cohesive summary of all of the things and the topics that were discussed in detail and depth and in whatever length in the entire Sabha.

Make sure this is an optional instruction. Whenever I ask you or tell you that the given sabha is less than an hour, it is relatively short, or there will be two types of sabhas:
- one that will be under an hour
- one that will be over an hour

Make sure that you keep the under an hour sabha summary relatively short compared to the sabha summary that you prepare for more than one hour
