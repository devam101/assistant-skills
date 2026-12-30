# Source language, Gujarati style, and localization

## Mandatory language decision tree

1. **A Gujarati source with no translation request:** keep it Gujarati. Do not translate it into English automatically, even if the UI framework defaults to English. Do not rewrite content merely to make it "presentational" unless the task permits editing. Use Gujarati headings and interface labels where they accompany Gujarati content.
2. **An English source with no translation request:** keep it English. Do not generate Gujarati simply because bilingual mode is possible.
3. **Mixed-language sources:** keep original language per substantive passage. Give UI labels a consistent language appropriate to the audience; if this choice materially changes meaning, ask which interface language to use.
4. **English-to-Gujarati translation explicitly requested:** locate available **approved original Gujarati, Gujarati reference files, terminology glossary and previous approved translations** before translating. Use original Gujarati wording as authoritative for proper names, philosophical/organisational terms and distinctive concepts. Translate only what remains necessary.
5. **Gujarati-to-English translation:** never infer this requirement from the presence of English UI or a platform. Carry it out only on a clearly explicit translation request, subject to more specific task instructions.
6. **Bilingual output/toggle/side-by-side:** include both only when explicitly requested or agreed. Ensure each variation is complete and aligned; never create partially translated charts, tooltips or error messages that mislead the reader. If translations aren't approved, do not label the interface "bilingual complete".

## SMVS Gujarati style integration

For any **explicit English → Gujarati translation** and any user-requested Gujarati SMVS prose editing:

1. **First load the current `d-guj-writing-style` skill** (the authenticated user's existing SMVS Gujarati writing-style instructions) if present. Its current instructions are authoritative on style. Do not freeze a dated copy of that skill inside this package.
2. If the user supplies a Gujarati reference from original source material, use it as a **content/terminology authority** in addition to the writing-style skill. A writing-style guide cannot substitute for the original source or supply missing doctrinal facts.
3. Use dignified, straightforward, Gujarati-first, leadership-ready phrasing. Avoid ornate/literary Sanskritized jargon and avoid casual transliteration. Retain established English terms only when clearer: e.g., `HOD`, `Portal`, `Approval`, `Role`, and designated software/product names.
4. Preserve names, titles, numerical values, dates, abbreviations, institutional authority, qualifiers and approval states without creative embellishment. Clearly distinguish a final decision from a proposal or pending review.
5. Prefer concise complete Gujarati paragraphs, readable headings, and tables for genuine comparisons, responsibilities or repeated attributes. Don't over-formalize a story or learning experience with unnecessary policy headings.
6. Use approved spellings for proper names and spiritual vocabulary. If an essential term remains ambiguous, mark for review rather than inventing a translation. Never misrepresent a Gujarati source as existing if it was not accessed.
7. Review finished Gujarati at the **visible UI level**, not merely the text: wrapping, glyph shaping, punctuation, numerals, line spacing, word breaks, card height, chart legend fit and navigation labels.

If `d-guj-writing-style` is unavailable, apply the conservative principles in items 2–7 and tell the user that the exact custom skill could not be consulted. Ask for the approved Gujarati style example/reference only if the lack materially compromises required accuracy.

## Technical language implementation

- Set `<html lang="gu">` for Gujarati-first and `<html lang="en">` for English-first content.
- Mark segments of the other language with `lang="en"` / `lang="gu"`.
- Use `dir="auto"` on unknown dynamic multilingual input when appropriate; Gujarati and English both render left-to-right, so do not force RTL.
- Good Gujarati fallback font stack: `"Hind Vadodara", "Noto Sans Gujarati", "Shruti", system-ui, sans-serif`. Good English fallback: `Inter, "Aptos", system-ui, -apple-system, "Segoe UI", sans-serif`. These are **font-family preferences, not font binaries**. Do not ship or expose font files without permission.
- Prefer line-height around 1.5–1.75 for Gujarati body text, and test varied character lengths. Avoid letter-spacing that breaks complex-script shaping.
- If adding a user-selected language switch, localize navigation, button labels, data visualizations, alerts, alt text, captions and source explanations—not only section titles. Test switching back and forth without losing view state.
- If user asks only for translation of selected excerpts, do not unexpectedly translate the entire page.
