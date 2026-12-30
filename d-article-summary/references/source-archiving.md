# Source Archiving

Read this reference whenever the Article Summary source must be saved in Google Drive.

## Archive Contract

- Require an explicitly named target Drive folder for the current run.
- Resolve the live folder and confirm the exact destination before uploading.
- Save the source artifact only. Do not create a separate summary PDF.
- Check the target folder for an existing copy of the same source before creating another one. Reuse the existing file and link when it is clearly the same source.
- Never overwrite a different file with the same name.

## Source-Type Rules

### Webpage

1. Open the supplied page and capture the accessible rendered content.
2. Use browser print-to-PDF so the archived file represents the webpage rather than a rewritten summary.
3. Preserve the page title and final source URL in the PDF where the print workflow supports them.
4. Stop if the meaningful content is paywalled, login-gated, blocked, or only partially rendered.

### Existing PDF

- Upload the original PDF unchanged.
- Do not rebuild, recompress, or restyle it unless the user explicitly requests that operation.

### Pasted Text or TXT

1. Preserve the source wording and order.
2. Format it as a clean document with a readable title, headings where present, paragraphs, spacing, page margins, and page numbers where appropriate.
3. Export the formatted source as a PDF and upload only that PDF.
4. Do not silently edit, rewrite, or summarise the text inside the archived source PDF.

### Images

- For one image, upload the original image in its existing format.
- For multiple images, preserve the supplied order, combine them into one readable PDF, and upload the PDF.
- Do not alter or enhance the images unless explicitly requested.

### DOCX and PPTX

- Upload DOCX and PPTX sources in their native formats by default.
- Convert to PDF only when the user explicitly requests PDF conversion.
- When conversion is requested, archive the PDF instead of also uploading the native source unless the user asks for both.

### Other Files

- Preserve and upload the original file unless the user explicitly requests a supported conversion.
- Perform a requested conversion only when it can be completed faithfully with the available tools.

## Naming and Verification

- Preserve the original filename for native uploaded files whenever practical.
- Name generated PDFs from the source title using filesystem-safe characters.
- If a different file already uses that name, append the processing date and then a numeric suffix if still required; never overwrite.
- After upload, re-read the target folder and verify the filename, file type, and destination.
- Obtain the verified Drive link for the Google Doc record.
