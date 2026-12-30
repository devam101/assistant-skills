---
name: Article Summary
description: Summarize articles, webpages, pasted text, PDFs, TXT files, images, DOCX, PPTX, and other readable sources into a direct Summary, Key Insights, and Actionable Steps record, then archive the source in a named Google Drive folder and save the record in a named Google Doc tab. Use when Devam asks for an article summary, text summary, webpage summary, or a concise non-reflective summary of supplied content.
---

# Article Summary

Turn supplied content into a faithful, straight-to-the-point summary, archive one source artifact, and save the result in the explicitly named Google Doc tab.

## Required Inputs

Identify the source before starting. When saving is requested, require all three destinations for the current run:

- target Google Drive folder for the source artifact
- target Google Doc
- target tab or subtab

Do not guess a missing destination. Ask for it before writing or uploading. A Drive folder mentioned only as background is not an instruction to upload there.

## Core Workflow

1. Inspect the supplied webpage, pasted text, or file and extract its readable content faithfully.
2. Identify the source's purpose, central ideas, and important qualifications without adding unsupported claims.
3. Draft the three required summary sections using the rules below.
4. Archive the source according to [references/source-archiving.md](references/source-archiving.md).
5. Resolve the named Google Doc and live tab structure, then save the record according to [references/google-doc-record.md](references/google-doc-record.md).
6. Verify both the archived source and the saved Google Doc entry before reporting completion.

## Summary Contract

Use the source language unless the user requests another language. Preserve natural mixed-language terminology, proper nouns, numbers, and important source-specific wording.

Use exactly these analytical sections:

1. `Summary`
2. `Key Insights`
3. `Actionable Steps`

Apply these rules:

- Make `Summary` a cohesive, direct account of what the source says.
- Make `Key Insights` a concise list of the most important ideas, distinctions, conclusions, or implications.
- Make `Actionable Steps` a short list of specific, verb-led actions the user can take.
- Permit careful inference in `Actionable Steps`, but keep every action reasonably supported by the source and do not overreach into generic advice.
- If no useful action can reasonably be supported, write `No clear actionable step is supported by the source.`
- Adapt the depth to the source while avoiding repetition between sections.
- State unclear, inaccessible, or incomplete source material briefly instead of guessing.

Do not add:

- reflective questions or reflective points
- reflective advice
- a separate evidence, examples, or important-details section
- practical-relevance commentary
- invented facts, quotes, or recommendations
- conversational lead-in text inside a saved record

## Failure Handling

- If a webpage is inaccessible, paywalled, login-gated, or only partially rendered, stop and explain what could not be captured.
- If a file cannot be read or converted faithfully, do not fabricate content or create a misleading archive.
- If the Drive folder, Google Doc, or named tab cannot be resolved confidently, stop and ask rather than choosing a nearby match.
- If verification fails after a write or upload, report the incomplete step accurately and do not claim the workflow is finished.
