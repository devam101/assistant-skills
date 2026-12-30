# Google Doc Record Saving

Read this reference whenever the Article Summary output must be saved in a Google Doc tab.

## Save Preconditions

Require the user to name both the target Google Doc and the target tab or subtab for the current run. Do not infer either destination from old instructions or a static registry.

## Live Resolution and Formatting

1. Resolve the current Google Doc by its supplied name, URL, or ID.
2. Inspect the document's live tab hierarchy and match the explicitly named tab or subtab.
3. Read enough existing content from that tab to identify its title pattern, date style, heading levels, spacing, bullets, language mix, and source-link layout.
4. Apply formatting in this order:
   - explicit instructions for the current run
   - live target-tab pattern
   - the base record structure below

If the live pattern is sparse or ambiguous, use clean headings and concise body text without inventing extra sections.

## Record Structure

Place these identifying fields before the analytical sections:

1. source title
2. date
3. clickable link to the verified archived source in Google Drive

Use the source publication date when it is clearly available. Otherwise use the processing date in the user's current timezone.

Then include exactly:

1. `Summary`
2. `Key Insights`
3. `Actionable Steps`

Do not add reflective questions, evidence sections, practical-relevance commentary, or a separate summary-file link.

## Write and Verification Discipline

- Insert the new entry at the top of the named tab and leave all existing entries below it.
- Do not modify unrelated tabs or rewrite previous entries.
- Ensure inserted paragraphs do not accidentally inherit an incorrect heading or list style from the insertion point.
- Normalize heading, body, bullet, and link styles after insertion when necessary.
- Re-read the target tab after writing and verify the entry position, section order, formatting, actionable-step brevity, and source link.
- Treat the workflow as complete only after both the Drive artifact and Google Doc entry have been verified.
