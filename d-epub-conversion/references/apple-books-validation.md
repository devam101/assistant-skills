# Apple Books and EPUB validation

Use this reference when the request includes chapter starts, a visible table of contents, fixed image pages, Apple Books, or email delivery.

## Package design

1. Keep mimetype as the first archive member and store it without compression.
2. Put every XHTML, stylesheet, image, navigation file, and NCX file used by the package in the OPF manifest.
3. Keep a deliberate spine order. For a book with three front image pages, a front-matter text document, a visible contents page, chapters, and an ending image, use:

   cover → information pages → front matter → contents → chapter documents → ending image

4. Use one normal contents document in the spine and one semantic nav document in the manifest. The normal document must not depend on epub:type="toc" for visibility.
5. Use a new dc:identifier for a revised edition imported alongside an existing Apple Books edition. Match that identifier in the NCX UID.

## Section splitting

- Map every final heading to its nearest direct child of the original XHTML body. A chapter heading may be inside an ordered-list wrapper, so split at that top-level wrapper rather than the heading node alone.
- Group front matter before the first requested chapter separately. Split each requested main chapter into its own XHTML file; retain secondary headings and text inside the parent chapter.
- Clone the source head for reflowable chapter files, but correct any relative URLs after moving files to a subfolder.
- Generate the visible contents, navigation document, and NCX only after headings, labels, IDs, and split-file paths are final.

## Fixed image pages

- Prefer img over SVG wrappers for maximum Apple Books reliability.
- Use CSS equivalent to:

      html, body { width: 100%; height: 100%; margin: 0; }
      body { display: flex; align-items: center; justify-content: center; }
      img { display: block; max-width: 100%; max-height: 100%; width: auto; height: auto; object-fit: contain; }

- Use descriptive alt text. Ensure page-image and cover-image resources use the exact manifest paths.
- Do not rely on intrinsic image size alone; constrain the rendered image so portrait pages retain their aspect ratio.

## Required checks

- Run unzip -t and EPUBCheck with zero errors or warnings.
- Parse OPF and assert spine order, manifest existence, and a unique cover image.
- Parse the visible contents page and assert its exact labels, intended count, no excluded headings, and a valid file#anchor target for every link.
- Inspect each split chapter to assert chapter A does not contain the next chapter heading.
- Scan all XHTML/NCX text for any content the user explicitly asked to remove.

## Apple Books check

Run this section only when the user explicitly requests Apple Books verification. Use Computer Use rather than assuming EPUBCheck proves rendering:

1. Open Apple Books and import the uniquely identified output.
2. Confirm it appears as a separate library item, then open it.
3. Inspect cover and every fixed image page; confirm actual visible text on reflowable pages.
4. Confirm the contents is an in-book page after the requested front matter, then activate at least one link.
5. Navigate across two adjacent chapter boundaries requested by the user and confirm each begins as a new document/page.
6. Confirm the final text section and end-page image sequence.

If Apple Books disables Import, check whether the package identifier duplicates an existing library copy. Rebuild with a new identifier, rerun package validation, and retry. Do not delete any existing library item unless the user explicitly asks.

## Delivery

Run delivery only when the user explicitly requests email. Send only the validated revision and verify the sent MIME tree includes the expected EPUB filename, application/epub+zip type, attachment byte size, recipient, subject, and SENT label. Otherwise provide the final local artifact path and stop.
