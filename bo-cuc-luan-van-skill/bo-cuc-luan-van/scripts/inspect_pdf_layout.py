#!/usr/bin/env python3
"""Bản đồ bố cục PDF luận văn: mốc phần, trang gần trống, thống kê."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARKER_RE = re.compile(
    r"^\s*(?P<label>"
    r"SỞ Y TẾ|"
    r"LỜI CAM ĐOAN|"
    r"LỜI CẢM ƠN|"
    r"MỤC LỤC|"
    r"DANH MỤC|"
    r"TÓM TẮT|"
    r"ABSTRACT|"
    r"ĐẶT VẤN ĐỀ|"
    r"CHƯƠNG\s+\d|"
    r"KẾT LUẬN|"
    r"KHUYẾN NGHỊ|"
    r"KIẾN NGHỊ|"
    r"TÀI LIỆU THAM KHẢO|"
    r"PHỤ LỤC|"
    r"Phụ lục\s+[IVXLC0-9]"
    r")",
    re.MULTILINE,
)


def extract_text(pdf: Path) -> str:
    if shutil.which("pdftotext"):
        r = subprocess.run(
            ["pdftotext", "-layout", str(pdf), "-"],
            check=False,
            capture_output=True,
            text=True,
        )
        if r.returncode == 0:
            return r.stdout
    # fallback: empty
    print("ERROR: cần pdftotext (poppler-utils)", file=sys.stderr)
    sys.exit(2)


def pages_from_text(text: str) -> list[str]:
    # pdftotext -layout dùng form feed giữa trang
    parts = text.split("\f")
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]
    return parts


def nonempty_lines(page: str) -> list[str]:
    return [ln for ln in page.splitlines() if ln.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Inspect thesis PDF layout landmarks")
    ap.add_argument("pdf", type=Path)
    ap.add_argument(
        "--near-empty",
        type=int,
        default=3,
        help="Trang có ≤ N dòng chữ được coi gần trống (mặc định 3)",
    )
    args = ap.parse_args(argv)
    if not args.pdf.is_file():
        print(f"ERROR: không thấy {args.pdf}", file=sys.stderr)
        return 2

    text = extract_text(args.pdf)
    pages = pages_from_text(text)
    print(f"PDF: {args.pdf}")
    print(f"Số trang: {len(pages)}")
    print()
    print("=== Bản đồ mốc ===")
    for i, page in enumerate(pages, 1):
        for m in MARKER_RE.finditer(page):
            line = page[m.start() : page.find("\n", m.start())]
            if "\n" not in page[m.start() :]:
                line = page[m.start() :]
            line = " ".join(line.split())
            # Bỏ dòng mục lục dạng bullet
            if line.startswith(("", "•", "-", "", "○", "o ")):
                continue
            print(f"trang {i:>3} | {line[:80]}")

    print()
    print(f"=== Trang gần trống (≤ {args.near_empty} dòng) ===")
    near = []
    for i, page in enumerate(pages, 1):
        n = len(nonempty_lines(page))
        if n <= args.near_empty:
            sample = " | ".join(nonempty_lines(page)[:2])[:70]
            near.append((i, n, sample))
            print(f"trang {i:>3} | dòng={n} | {sample}")
    if not near:
        print("(không có)")

    print()
    print("=== Độ dài chữ theo trang (ký tự strip) ===")
    lengths = [len(p.strip()) for p in pages]
    if lengths:
        print(
            f"min={min(lengths)} median={sorted(lengths)[len(lengths)//2]} "
            f"max={max(lengths)} mean={sum(lengths)//len(lengths)}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
