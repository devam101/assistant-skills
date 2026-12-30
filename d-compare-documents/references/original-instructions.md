---
name: "Compare Documents"
description: "Compare two or more PDFs, Word files, or mixed document formats and report exact textual, punctuation, structural, and page-level discrepancies."
---

# Compare Documents

Use this skill when the user asks to compare documents, verify whether one file matches another, find every difference between versions, check whether a PDF matches a Word file, or analyze a set of files for discrepancies.

This skill is for high-sensitivity document QA. Default to finding the smallest meaningful differences, including:

- changed words
- changed numbers
- changed punctuation
- changed capitalization
- missing or added text
- reordered text
- page-count differences
- section-heading differences
- table-text differences that are extractable as text

Do not silently collapse the task into a loose summary. The default expectation is exhaustive comparison with evidence.

## Primary Goal

When given two or more files, identify:

1. whether the documents are exactly identical textually,
2. whether they are only different because of punctuation, spacing, case, diacritics, or extraction noise,
3. where the real content differences are,
4. which pages or sections are fully correct,
5. which pages or sections contain discrepancies,
6. whether any pages appear image-only or OCR-dependent.

## Supported Inputs

Prefer direct comparison for:

- `.pdf`
- `.docx`
- `.txt`
- `.md`
- `.rtf`
- `.doc`
- `.odt`

Mixed-format comparison is allowed, especially:

- PDF vs DOCX
- PDF vs PDF
- DOCX vs DOCX
- DOCX vs TXT
- PDF vs TXT

If a file is image-only, scanned, encrypted, or otherwise not text-extractable, do not pretend the comparison is complete. State that OCR or manual visual review is required.

## Default Comparison Contract

Unless the user says otherwise, do all of the following:

1. Extract text from every page or text-bearing unit of every file.
2. Run a strict comparison that preserves punctuation and case.
3. Run a normalized comparison that reduces false mismatches from whitespace, smart quotes, diacritics, and similar extraction artifacts.
4. Report page-count or structural-count differences first.
5. Report exact discrepancy snippets with enough surrounding context to locate them quickly.
6. Report both:
   - sections/pages that fully match,
   - sections/pages that do not match.

Do not report only failures if large parts are correct. Confirm the verified-correct areas too.

## How To Compare Multiple Files

If exactly two files are provided:

- compare them directly.

If more than two files are provided and no baseline is specified:

- treat the first file as the reference,
- compare each later file against it,
- state that assumption.

If the user asks for "all differences across all files" or pairwise comparison:

- compare every file against every other file.

## Workflow

1. Identify the file set and establish whether the task is:
   - strict version diff,
   - normalized content verification,
   - section-by-section QA,
   - page-by-page QA,
   - or mixed textual plus visual review.
2. Extract text using the local helper script:
   - `scripts/compare_documents.py`
3. Review extraction warnings before drawing conclusions.
4. Compare in two passes:
   - strict pass for exact wording and punctuation,
   - normalized pass for meaning-level verification.
5. If page alignment differs between formats, do not force page-number equality as proof of mismatch.
   - Fall back to section-level or flow-order comparison.
6. Separate real content defects from formatting-only noise.
7. Produce a concise but complete discrepancy report with evidence.

## Required Output Shape

For each comparison pair, provide:

1. file names compared
2. extraction status and any warnings
3. page-count or structure-count differences
4. whether the files are:
   - exact textual match,
   - normalized textual match,
   - or materially different
5. pages/sections confirmed correct
6. pages/sections with discrepancies
7. discrepancy list with short evidence snippets
8. unresolved limitations, such as OCR or layout-only uncertainty

## Reporting Rules

- Preserve exact differing text in the discrepancy examples when possible.
- Call out punctuation-only changes separately when the wording is otherwise identical.
- Call out number changes separately because they are high-risk.
- If normalization makes two passages appear equal, still surface any remaining concrete strict-pass differences.
- If the user asks to ignore diacritics or minor formatting, still record that this was a normalized-pass assumption.
- If the comparison cannot confirm images, captions, footnotes, headers, or marginal notes reliably, say so explicitly.

## Better And More Efficient Modes

Offer or use these modes when they improve the task:

- `Strict textual diff`
  - Best for version-control style review where punctuation and case matter.
- `Normalized verification`
  - Best for checking whether a publication PDF faithfully carries over the source text while ignoring minor formatting noise.
- `Section-aware comparison`
  - Best when page numbers shifted between versions.
- `Pairwise matrix comparison`
  - Best when many versions need cross-checking.
- `OCR-assisted scan review`
  - Best for scanned PDFs or image-heavy files.
- `Visual-layout review`
  - Best when the user really means "everything", including missing headers, line breaks, table overflow, captions, or page composition.
- `Red-flag review`
  - Prioritize only critical differences such as wording changes, omitted lines, numbering changes, names, dates, and figures.

## Efficiency Suggestions

When appropriate, suggest these improvements:

- Use one reference file and compare all variants against it instead of doing manual ad hoc reads.
- Store raw extracted text and per-page dumps in a temp folder so later reruns can focus only on changed files.
- Split findings into:
  - exact differences,
  - normalized-only differences,
  - extraction warnings.
- Add heading detection for long documents so pagination drift does not produce false alarms.
- Render PDF pages for visual review only after textual comparison, not before.
- Use OCR only on pages that fail text extraction instead of on the whole file.
- For recurring workflows, keep a reusable discrepancy JSON plus a short human summary.

## Helper Script

Use the local helper script in this skill folder:

```bash
python3 scripts/compare_documents.py file1.pdf file2.docx
python3 scripts/compare_documents.py reference.docx revised.docx appendix.pdf --all-pairs
python3 scripts/compare_documents.py old.pdf new.pdf --report-dir ./compare-output
```

The script produces a machine-readable JSON report and extracted-text artifacts for inspection.

If the default Python environment is missing document packages, use the bundled Codex workspace Python after calling `load_workspace_dependencies`.

## Escalation Rules

Escalate to OCR, page-image review, or manual visual inspection when:

- a PDF page extracts no text,
- the file appears scanned,
- tables are visually present but not text-extractable,
- footnotes/endnotes appear visually but are missing from extracted text,
- the user explicitly asks for visual/layout differences too.

Do not claim a fully exhaustive result if those conditions remain unresolved.
