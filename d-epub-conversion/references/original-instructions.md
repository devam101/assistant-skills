---
name: epub-conversion
description: Create, repair, or revise reflowable EPUB books with embedded pages, a visible clickable contents page, chapter breaks, package validation, and optional Apple Books verification.
---

# EPUB Conversion

Use this skill for EPUB creation or repair, especially when a reflowable manuscript needs fixed image pages, a visible table of contents, reader-safe chapter starts, or Apple Books compatibility. Do not use it for PDF-only publishing or general document editing.

## Before changing anything

- Inspect the supplied EPUB or source document first. Treat it as the content and styling baseline; preserve it and produce a separately named revision unless replacement is explicitly requested.
- Resolve the source of truth for the manuscript, images, required contents entries, and chapter boundaries. Ask only about choices that materially affect the book: which headings belong in contents or which headings must start a new reader page. Apple Books testing and email delivery are optional services, not default steps.
- Do not infer permission to email, upload, import into a library, or remove an existing book. A request to verify in Apple Books authorizes a local import, but not deletion of existing library copies.

## EPUB build rules

- Keep body text reflowable. Use dedicated XHTML spine documents for sections that must begin on a new reader page; CSS page-break rules alone are not reliable across Apple Books and other readers.
- Make the visible table of contents a normal spine XHTML document with ordinary clickable links. Keep a separate EPUB navigation document (properties="nav") and, when compatibility is needed, NCX; reader settings navigation is not a substitute for the visible contents page.
- Build every contents entry from the final heading/anchor map. Validate every link resolves to one existing XHTML anchor. Include only the heading levels the user selects.
- For fixed image pages, use standalone XHTML documents with normal img elements, dimensions constrained with max-width: 100% and max-height: 100%, and image assets listed in the OPF manifest. Preserve cover metadata and use a manifest cover-image property.
- When splitting XHTML into subfolders, update relative stylesheet and image paths. Preserve the original document head/style rules unless a targeted compatibility repair is required.
- Give a revised EPUB a new package identifier when it must coexist with an imported Apple Books copy; retain title/language/metadata unless the user requests metadata changes.
- Do not delete, add, or rewrite manuscript material beyond the user-approved content edits.

## Validate and deliver

- Validate archive integrity and run EPUBCheck. Verify the first ZIP entry is uncompressed mimetype, every manifest/spine reference exists, image assets are non-empty, contents links resolve, chapter-spine ordering is correct, and excluded content/headings are absent where relevant.
- Perform Apple Books verification only when the user explicitly asks for it. Then read and use the computer-use skill, import the final uniquely identified output, and visually confirm text, fixed image pages, the visible contents page, a contents jump, requested chapter starts, and the final page sequence. Stop immediately if the user asks not to test.
- Do not claim reader verification from package validation alone. Send email only when the user explicitly requests delivery. Then attach the exact validated artifact and verify recipient, subject, filename, MIME type, attachment size, and Sent status.

Read [Apple Books and validation details](references/apple-books-validation.md) when packaging, splitting, or testing an EPUB.
