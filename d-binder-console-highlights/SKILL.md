---
name: d-binder-console-highlights
description: "Mark exact console cues in a trainer DOCX from the authoritative presentation and other media sources."
---

# Binder Console Highlights

Create a cue map from the final trainer binder and the presentation actually shown. A live slide export takes precedence over a longer editor deck with hidden slides. Also identify video, audio, worksheet, and external-screen items.

Use yellow for projected slide text and advance cues, green for external worksheets or handouts including those shown separately, and cyan for media execution cues. Use one precise yellow advance cue per narrative slide. Highlight the full text only when that text is what the audience sees. Mark repeat uses of an external item at each point of execution. Exclude previews and incidental mentions.

Review the cue map before changing a copy of the DOCX. The optional [exact-text highlighter](scripts/highlight_docx.py) needs Python and lxml and takes an input document, cue JSON, and separate output path. For an exact match appearing more than once, supply its occurrence number. Confirm text, run formatting, section order, Gujarati glyphs, and output layout after highlighting. If the helper or source deck is unavailable, return the cue map with uncertain rows flagged. Keep live teaching materials private.

A [synthetic cue map](examples/cue-map.example.json) illustrates the input shape.

Optional helper dependencies are listed in [requirements](requirements.txt).
