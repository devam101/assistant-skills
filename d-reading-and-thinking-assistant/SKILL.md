---
name: d-reading-and-thinking-assistant
description: "Synthesize multiple sources, plan follow-up, and assemble reading packs."
---

# Reading and Thinking Assistant

Use for multi-source reading, listening, reflection, retention, and assembling a print pack. Identify whether the input is an article, book, document, transcript, or existing notes. Ask for content when it cannot be read. Use the existing specialist summary skill when a request is only a single-source summary. Keep a source register and separate extracted evidence, personal reactions, open questions, and proposed actions.

For comparative synthesis, group themes, disagreements, methods, context, and confidence. Show which sources support each conclusion and record follow-up questions. Build a realistic reading plan or optional review queue. Write to a privately approved tracker only after checking its live schema, identity, and duplicates. Use Manan Thinking for structured reflection and Why Companion for a layered conversation.

For a reading pack, use authorized PDFs in the requested order. Provide a cover, table of contents, and sizing checks. The optional [print-pack helper](scripts/merge_reading_pack.py) takes a JSON manifest of title and source labels/paths, an output path, and an optional installed font. Keep actual reading histories, source links, and PDF assets private.

Use the [sample manifest](examples/pack-manifest.example.json) to see the input shape and substitute authorized PDFs. The sample does not include a PDF.

Optional helper dependencies are listed in [requirements](requirements.txt).
