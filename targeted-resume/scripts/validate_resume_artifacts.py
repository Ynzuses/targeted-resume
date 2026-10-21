"""Read-only PDF checks for company resumes and research CVs.

Exit 0: requested automatic checks pass; 1: constraint/review finding;
2: inspection/argument error. Visual review is ALWAYS a separate step.
Geometry thresholds are review heuristics, not universal CV requirements.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def extract_text(pdf: Path) -> tuple[int, str]:
    try:
        import pymupdf
    except ImportError:
        pass
    else:
        with pymupdf.open(pdf) as document:
            return document.page_count, "\n".join(page.get_text() for page in document)

    try:
        from pypdf import PdfReader
    except ImportError:
        pass
    else:
        reader = PdfReader(str(pdf))
        return len(reader.pages), "\n".join(page.extract_text() or "" for page in reader.pages)

    executable = shutil.which("pdftotext")
    if executable:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "resume.txt"
            subprocess.run([executable, "-layout", str(pdf), str(output)], check=True)
            text = output.read_text(encoding="utf-8", errors="replace")
        # pdftotext emits a form feed for each page, including the last.
        return text.count("\f"), text
    raise RuntimeError("Use an approved environment with PyMuPDF/pypdf or pdftotext")


def inspect_layout(
    pdf: Path,
    *,
    header_band: float = 36,
    footer_band: float = 36,
    bottom_gap_ratio: float = 0.22,
    final_gap_ratio: float = 0.33,
    min_body_font: float = 9.5,
    small_text_ratio: float = 0.25,
) -> tuple[list[dict], list[str]]:
    import pymupdf

    metrics, findings = [], []
    with pymupdf.open(pdf) as document:
        for index, page in enumerate(document):
            number = index + 1
            if page.rotation:
                findings.append(f"page {number}: ROTATED_PAGE inspect geometry visually")
                continue
            body_end = page.rect.height - footer_band
            body_height = body_end - header_band
            if body_height <= 0:
                raise ValueError(f"Header/footer exclusions consume page {number}")
            # Exclude running headers and footers by span midpoint. Do not let
            # a page number close to the paper edge disguise a sparse body.
            spans = [
                span
                for block in page.get_text(
                    "dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
                )["blocks"]
                for line in block.get("lines", [])
                for span in line["spans"]
                if span["text"].strip()
                and header_band <= (span["bbox"][1] + span["bbox"][3]) / 2 <= body_end
            ]
            if not spans:
                findings.append(f"page {number}: NO_BODY_TEXT blank/image-only or exclusions need review")
                metrics.append({"page": number, "body_bottom": None, "gap_ratio": 1.0, "small_ratio": None})
                continue
            bottom = max(span["bbox"][3] for span in spans)
            gap_ratio = max(0.0, body_end - bottom) / body_height
            chars = sum(len(span["text"].strip()) for span in spans)
            small = sum(len(span["text"].strip()) for span in spans if span["size"] < min_body_font)
            small_ratio = small / chars
            metrics.append({"page": number, "body_bottom": bottom, "gap_ratio": gap_ratio, "small_ratio": small_ratio})
            final = number == document.page_count
            threshold = final_gap_ratio if final else bottom_gap_ratio
            if gap_ratio > threshold:
                code = "FINAL_PAGE_BOTTOM_GAP" if final else "NONFINAL_BOTTOM_GAP"
                findings.append(f"page {number}: {code} {gap_ratio:.1%} > {threshold:.1%}; review flow, not a fill quota")
            if small_ratio > small_text_ratio:
                findings.append(
                    f"page {number}: SMALL_BODY_TEXT {small_ratio:.1%} of body characters below {min_body_font:g} pt"
                )
    return metrics, findings


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return parsed


def ratio(value: str) -> float:
    parsed = float(value)
    if not 0 <= parsed <= 1:
        raise argparse.ArgumentTypeError("must be between 0 and 1")
    return parsed


def nonnegative(value: str) -> float:
    parsed = float(value)
    if not 0 <= parsed < float("inf"):
        raise argparse.ArgumentTypeError("must be finite and nonnegative")
    return parsed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--purpose", choices=["company", "research"], default="company")
    parser.add_argument("--max-bytes", type=positive_int, default=2_000_000)
    parser.add_argument("--max-pages", type=positive_int, help="Hard cap; default company=1, research=review above 2")
    parser.add_argument("--require", action="append", default=[])
    parser.add_argument("--forbid", action="append", default=[])
    parser.add_argument("--layout", choices=["auto", "required", "skip"], default="auto")
    parser.add_argument("--header-band", type=nonnegative, default=36, help="Top exclusion strip in PDF points")
    parser.add_argument("--footer-band", type=nonnegative, default=36, help="Bottom exclusion strip in PDF points")
    parser.add_argument("--bottom-gap-ratio", type=ratio, default=0.22)
    parser.add_argument("--final-gap-ratio", type=ratio, default=0.33)
    parser.add_argument("--min-body-font", type=nonnegative, default=9.5)
    parser.add_argument("--small-text-ratio", type=ratio, default=0.25)
    args = parser.parse_args(argv)

    if not args.pdf.is_file():
        print(f"ERROR: file not found: {args.pdf}", file=sys.stderr)
        return 2
    try:
        pages, text = extract_text(args.pdf)
        size = args.pdf.stat().st_size
    except Exception as exc:
        print(f"ERROR: unable to inspect PDF: {exc}", file=sys.stderr)
        return 2

    failures, reviews = [], []
    maximum = args.max_pages if args.max_pages is not None else (1 if args.purpose == "company" else None)
    if size > args.max_bytes:
        failures.append(f"PDF is {size} bytes; limit is {args.max_bytes}")
    if not pages or not text.strip():
        failures.append("No extractable text/pages; check for blank or image-only PDF")
    if maximum is not None and pages > maximum:
        failures.append(f"page count {pages} exceeds {maximum}")
    elif maximum is None and pages > 2:
        reviews.append("RESEARCH_LENGTH above 2 pages; confirm career stage and recipient requirements")
    for phrase in args.require:
        if phrase not in text:
            failures.append(f"required text missing: {phrase!r}")
    for phrase in args.forbid:
        if phrase in text:
            failures.append(f"forbidden text present: {phrase!r}")

    metrics, layout_status = [], "SKIPPED"
    if args.layout != "skip":
        try:
            metrics, findings = inspect_layout(
                args.pdf, header_band=args.header_band, footer_band=args.footer_band,
                bottom_gap_ratio=args.bottom_gap_ratio, final_gap_ratio=args.final_gap_ratio,
                min_body_font=args.min_body_font, small_text_ratio=args.small_text_ratio,
            )
            reviews.extend(findings)
            layout_status = "CHECKED"
        except ImportError:
            if args.layout == "required":
                print("ERROR: layout inspection requires PyMuPDF in an approved environment", file=sys.stderr)
                return 2
            layout_status = "UNAVAILABLE"
            reviews.append("LAYOUT_UNAVAILABLE text-only fallback; geometry and fonts remain unverified")
        except Exception as exc:
            print(f"ERROR: unable to inspect layout: {exc}", file=sys.stderr)
            return 2

    print(f"PDF={args.pdf}\nPURPOSE={args.purpose}\nPAGES={pages}\nBYTES={size}\nLAYOUT={layout_status}")
    for metric in metrics:
        bottom = "none" if metric["body_bottom"] is None else f"{metric['body_bottom']:.1f}pt"
        small = "unknown" if metric["small_ratio"] is None else f"{metric['small_ratio']:.1%}"
        print(f"PAGE={metric['page']} BODY_BOTTOM={bottom} BOTTOM_GAP={metric['gap_ratio']:.1%} SMALL_TEXT={small}")
    for failure in failures:
        print(f"FAIL={failure}")
    for review in reviews:
        print(f"REVIEW={review}")
    print("VISUAL_REVIEW=REQUIRED_SEPARATELY")
    status = "FAIL" if failures else "REVIEW_REQUIRED" if reviews else (
        "TEXT_CHECKS_PASS_LAYOUT_SKIPPED" if args.layout == "skip" else "AUTOMATED_CHECKS_PASS"
    )
    print(f"STATUS={status}")
    return 1 if failures or reviews else 0


if __name__ == "__main__":
    raise SystemExit(main())
