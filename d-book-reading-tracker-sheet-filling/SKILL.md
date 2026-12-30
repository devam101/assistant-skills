---
name: d-book-reading-tracker-sheet-filling
description: "Prepare or verify book tracker entries using the existing sheet schema and duplicate checks."
---

# Book Reading Tracker Sheet Filling

Add or correct a book entry in the approved reading tracker. Identify the workbook, destination sheet, current columns and validations, and approved defaults. Use a title and author check to avoid duplicate rows. Resolve editions, formats, or ambiguous matches before writing if the decision changes the record.

Use the supplied title, author, category, availability, and reading status only where the live schema supports them. Preserve existing row styles, formulas, naming, and sorting. Derive neither reading progress nor completion from a request to add a book. Preview proposed rows and update only the authorized cells. Read back the row and report which fields could not be resolved. With no access, return a draft row matching the known schema.

The [synthetic row](examples/row.example.json) illustrates the input. Use the live header and validation map for actual writes.
