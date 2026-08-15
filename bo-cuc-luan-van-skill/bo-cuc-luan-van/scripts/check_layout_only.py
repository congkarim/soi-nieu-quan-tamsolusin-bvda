#!/usr/bin/env python3
"""
Gate layout-only: so sánh văn bản chuẩn hóa giữa hai PDF.

Bỏ: form-feed, khoảng trắng thừa, dòng chỉ là số trang.
Cho phép chênh lệch khi khối được di chuyển cố ý (--allow-move).
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

PAGE_NUM_ONLY = re.compile(r"^\s*\d+\s*$")
WS = re.compile(r"\s+")


def extract_text(pdf: Path) -> str:
    if not shutil.which("pdftotext"):
        print("ERROR: cần pdftotext", file=sys.stderr)
        sys.exit(2)
    r = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        check=False,
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        sys.exit(2)
    return r.stdout


def normalize(text: str) -> str:
    lines = []
    for raw in text.replace("\f", "\n").splitlines():
        line = raw.strip()
        if not line:
            continue
        if PAGE_NUM_ONLY.match(line):
            continue
        lines.append(WS.sub(" ", line))
    return "\n".join(lines)


def tokens(norm: str) -> list[str]:
    # tách theo dòng để diff thô
    return [ln for ln in norm.splitlines() if ln]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check PDF change is layout-only")
    ap.add_argument("before", type=Path)
    ap.add_argument("after", type=Path)
    ap.add_argument(
        "--allow-move",
        action="store_true",
        help="PASS nếu cùng tập dòng (multiset) dù thứ tự khác — di chuyển khối",
    )
    ap.add_argument(
        "--max-diff-lines",
        type=int,
        default=0,
        help="Cho phép tối đa N dòng khác nhau (mặc định 0)",
    )
    args = ap.parse_args(argv)

    for p in (args.before, args.after):
        if not p.is_file():
            print(f"ERROR: không thấy {p}", file=sys.stderr)
            return 2

    a = tokens(normalize(extract_text(args.before)))
    b = tokens(normalize(extract_text(args.after)))

    if a == b:
        print("PASS: văn bản chuẩn hóa giống hệt (layout-only / không đổi chữ)")
        return 0

    from collections import Counter

    ca, cb = Counter(a), Counter(b)
    if ca == cb:
        msg = "cùng multiset dòng, thứ tự khác (khối đã dịch chuyển)"
        if args.allow_move:
            print(f"PASS (--allow-move): {msg}")
            return 0
        print(f"FAIL: {msg}. Chạy lại với --allow-move nếu cố ý.")
        return 1

    only_a = list((ca - cb).elements())
    only_b = list((cb - ca).elements())
    n_diff = len(only_a) + len(only_b)
    print(f"DIFF: dòng chỉ có trước={len(only_a)}, chỉ có sau={len(only_b)}, tổng={n_diff}")
    for label, rows in (("CHỈ TRƯỚC", only_a[:20]), ("CHỈ SAU", only_b[:20])):
        if rows:
            print(f"--- {label} (≤20) ---")
            for r in rows:
                print(r[:100])
    if n_diff <= args.max_diff_lines:
        print(f"PASS: trong ngưỡng --max-diff-lines={args.max_diff_lines}")
        return 0
    print("FAIL: nội dung chữ/số có thể đã đổi — kiểm tra thủ công.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
