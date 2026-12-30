from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import unicodedata
from dataclasses import asdict, dataclass
from itertools import combinations
from pathlib import Path


SUPPORTED_TEXTUTIL = {".doc", ".docx", ".odt", ".rtf"}


@dataclass
class Segment:
    label: str
    text: str


@dataclass
class ExtractionResult:
    path: str
    file_type: str
    pages: list[Segment]
    flow: list[Segment]
    warnings: list[str]


def strip_diacritics(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def normalize_strict(text: str) -> str:
    replacements = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u00a0": " ",
        "\t": " ",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.replace("\r\n", "\n").replace("\r", "\n")


def normalize_loose(text: str) -> str:
    text = strip_diacritics(normalize_strict(text))
    text = re.sub(r"(\w)-\s+(\w)", r"\1\2", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def words_only(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", normalize_loose(text)))


def strict_tokens(text: str) -> list[str]:
    return re.findall(r"\w+|[^\w\s]", normalize_strict(text), flags=re.UNICODE)


def loose_tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", normalize_loose(text))


def shorten(text: str, limit: int = 240) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 3] + "..."


def diff_chunks(left_tokens: list[str], right_tokens: list[str], limit: int = 80) -> list[dict]:
    matcher = difflib.SequenceMatcher(None, left_tokens, right_tokens, autojunk=False)
    chunks: list[dict] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        left = " ".join(left_tokens[i1:i2]).strip()
        right = " ".join(right_tokens[j1:j2]).strip()
        chunks.append(
            {
                "type": tag,
                "left": shorten(left),
                "right": shorten(right),
                "left_count": i2 - i1,
                "right_count": j2 - j1,
            }
        )
        if len(chunks) >= limit:
            break
    return chunks


def extract_docx(path: Path) -> ExtractionResult:
    try:
        from docx import Document
    except ModuleNotFoundError:
        result = extract_textutil(path)
        result.warnings.append("Used textutil fallback for DOCX extraction because python-docx was unavailable.")
        return result

    doc = Document(path)
    flow: list[Segment] = []
    warnings: list[str] = []
    para_count = 0
    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        if text:
            para_count += 1
            flow.append(Segment(label=f"paragraph:{para_count}", text=text))
    for table_index, table in enumerate(doc.tables, start=1):
        for row_index, row in enumerate(table.rows, start=1):
            cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if cells:
                flow.append(Segment(label=f"table:{table_index}:row:{row_index}", text=" | ".join(cells)))
    if not flow:
        warnings.append("No extractable text found in DOCX.")
    return ExtractionResult(path=str(path), file_type=path.suffix.lower(), pages=[], flow=flow, warnings=warnings)


def extract_pdf(path: Path) -> ExtractionResult:
    try:
        from pypdf import PdfReader
    except ModuleNotFoundError:
        try:
            from PyPDF2 import PdfReader
        except ModuleNotFoundError as exc:
            raise RuntimeError(
                "PDF extraction requires pypdf or PyPDF2 in the active Python environment."
            ) from exc

    reader = PdfReader(str(path))
    pages: list[Segment] = []
    flow: list[Segment] = []
    warnings: list[str] = []
    for page_no, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append(Segment(label=f"page:{page_no}", text=text))
        if text:
            for line_index, line in enumerate(text.splitlines(), start=1):
                cleaned = line.strip()
                if cleaned:
                    flow.append(Segment(label=f"page:{page_no}:line:{line_index}", text=cleaned))
        else:
            warnings.append(f"Page {page_no} has no extractable text. OCR or visual review may be required.")
    return ExtractionResult(path=str(path), file_type=path.suffix.lower(), pages=pages, flow=flow, warnings=warnings)


def extract_textutil(path: Path) -> ExtractionResult:
    proc = subprocess.run(
        ["textutil", "-convert", "txt", "-stdout", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    warnings: list[str] = []
    if proc.returncode != 0:
        stderr = shorten(proc.stderr or "textutil failed")
        raise RuntimeError(f"textutil extraction failed for {path.name}: {stderr}")
    lines = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    flow = [Segment(label=f"line:{idx}", text=line) for idx, line in enumerate(lines, start=1)]
    if not flow:
        warnings.append("No extractable text returned by textutil.")
    return ExtractionResult(path=str(path), file_type=path.suffix.lower(), pages=[], flow=flow, warnings=warnings)


def extract_plaintext(path: Path) -> ExtractionResult:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    flow = [Segment(label=f"line:{idx}", text=line) for idx, line in enumerate(lines, start=1)]
    warnings = [] if flow else ["No extractable text found in plaintext file."]
    return ExtractionResult(path=str(path), file_type=path.suffix.lower(), pages=[], flow=flow, warnings=warnings)


def extract_document(path: Path) -> ExtractionResult:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return extract_pdf(path)
    if suffix == ".docx":
        return extract_docx(path)
    if suffix in {".txt", ".md"}:
        return extract_plaintext(path)
    if suffix in SUPPORTED_TEXTUTIL:
        return extract_textutil(path)
    raise ValueError(f"Unsupported file type: {path.suffix or path.name}")


def compare_pages(left: ExtractionResult, right: ExtractionResult) -> dict:
    if not left.pages and not right.pages:
        return {"available": False}
    max_pages = max(len(left.pages), len(right.pages))
    per_page = []
    matching_pages = []
    differing_pages = []
    for idx in range(max_pages):
        left_page = left.pages[idx].text if idx < len(left.pages) else ""
        right_page = right.pages[idx].text if idx < len(right.pages) else ""
        strict_equal = normalize_strict(left_page).strip() == normalize_strict(right_page).strip()
        loose_equal = normalize_loose(left_page) == normalize_loose(right_page)
        if strict_equal and loose_equal:
            matching_pages.append(idx + 1)
        else:
            differing_pages.append(idx + 1)
        per_page.append(
            {
                "page": idx + 1,
                "left_present": idx < len(left.pages),
                "right_present": idx < len(right.pages),
                "strict_match": strict_equal,
                "normalized_match": loose_equal,
                "left_excerpt": shorten(left_page),
                "right_excerpt": shorten(right_page),
            }
        )
    return {
        "available": True,
        "left_page_count": len(left.pages),
        "right_page_count": len(right.pages),
        "matching_pages": matching_pages,
        "differing_pages": differing_pages,
        "per_page": per_page,
    }


def compare_flow(left: ExtractionResult, right: ExtractionResult) -> dict:
    left_text = "\n".join(segment.text for segment in left.flow)
    right_text = "\n".join(segment.text for segment in right.flow)

    strict_equal = normalize_strict(left_text).strip() == normalize_strict(right_text).strip()
    normalized_equal = normalize_loose(left_text) == normalize_loose(right_text)
    words_equal = words_only(left_text) == words_only(right_text)

    strict_diff = diff_chunks(strict_tokens(left_text), strict_tokens(right_text))
    normalized_diff = diff_chunks(loose_tokens(left_text), loose_tokens(right_text))

    return {
        "strict_match": strict_equal,
        "normalized_match": normalized_equal,
        "word_only_match": words_equal,
        "punctuation_or_case_only": words_equal and not strict_equal,
        "left_units": len(left.flow),
        "right_units": len(right.flow),
        "strict_changes": strict_diff,
        "normalized_changes": normalized_diff,
    }


def compare_pair(left: ExtractionResult, right: ExtractionResult) -> dict:
    page_result = compare_pages(left, right)
    flow_result = compare_flow(left, right)
    return {
        "left": left.path,
        "right": right.path,
        "warnings": sorted(set(left.warnings + right.warnings)),
        "page_comparison": page_result,
        "flow_comparison": flow_result,
    }


def write_extraction_artifacts(report_dir: Path, result: ExtractionResult) -> None:
    stem = Path(result.path).stem
    out_dir = report_dir / stem
    out_dir.mkdir(parents=True, exist_ok=True)
    if result.pages:
        (out_dir / "pages.txt").write_text(
            "\n\n".join(f"[{segment.label}]\n{segment.text}" for segment in result.pages),
            encoding="utf-8",
        )
    (out_dir / "flow.txt").write_text(
        "\n".join(f"[{segment.label}] {segment.text}" for segment in result.flow),
        encoding="utf-8",
    )
    (out_dir / "warnings.txt").write_text("\n".join(result.warnings), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compare PDFs, Word files, and mixed text documents.")
    parser.add_argument("files", nargs="+", help="Two or more files to compare.")
    parser.add_argument("--all-pairs", action="store_true", help="Compare every file against every other file.")
    parser.add_argument(
        "--report-dir",
        type=Path,
        default=Path.cwd() / "tmp" / "compare_documents",
        help="Directory for JSON output and extracted text artifacts.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if len(args.files) < 2:
        raise SystemExit("Provide at least two files.")

    files = [Path(file).expanduser().resolve() for file in args.files]
    missing = [str(path) for path in files if not path.exists()]
    if missing:
        raise SystemExit("Missing files:\n" + "\n".join(missing))

    args.report_dir.mkdir(parents=True, exist_ok=True)

    extracted = [extract_document(path) for path in files]
    for result in extracted:
        write_extraction_artifacts(args.report_dir, result)

    if args.all_pairs:
        pair_indexes = list(combinations(range(len(extracted)), 2))
        mode = "all_pairs"
    else:
        pair_indexes = [(0, idx) for idx in range(1, len(extracted))]
        mode = "reference_first"

    comparisons = [compare_pair(extracted[left], extracted[right]) for left, right in pair_indexes]
    report = {
        "mode": mode,
        "files": [asdict(result) for result in extracted],
        "comparisons": comparisons,
    }

    report_path = args.report_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(str(report_path))


if __name__ == "__main__":
    main()
