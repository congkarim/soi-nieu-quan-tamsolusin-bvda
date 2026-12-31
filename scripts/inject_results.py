#!/usr/bin/env python3
"""Thay token {{TABLE:…}} / {{VALUE:…}} từ results bundle (ADR-030).

  python3 scripts/inject_results.py INPUT.md -o OUTPUT.md
  python3 scripts/inject_results.py INPUT.md --dry-run

Đọc data_version từ .ai/state.yaml → analysis/outputs/<data_version>/results.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Thiếu PyYAML", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".ai" / "state.yaml"

TABLE_RE = re.compile(r"\{\{TABLE:([^}]+)\}\}")
VALUE_RE = re.compile(r"\{\{VALUE:([^}]+)\}\}")


def load_binding() -> tuple[str | None, Path | None]:
    with STATE_PATH.open(encoding="utf-8") as f:
        state = yaml.safe_load(f)
    binding = state.get("manuscript_binding") or {}
    dv = binding.get("data_version")
    if not dv:
        return None, None
    bundle = ROOT / "analysis" / "outputs" / str(dv)
    return str(dv), bundle


def load_results(bundle: Path) -> dict:
    path = bundle / "results.json"
    if not path.is_file():
        raise FileNotFoundError(f"Thiếu {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def inject(text: str, results: dict, bundle: Path) -> tuple[str, list[str]]:
    errs: list[str] = []
    values = results.get("values") or {}
    tables = results.get("tables") or {}

    def repl_value(m: re.Match) -> str:
        key = m.group(1).strip()
        if key not in values:
            errs.append(f"VALUE không có trong results.json: {key}")
            return m.group(0)
        val = values[key]
        if val is None:
            return "—"
        if isinstance(val, dict):
            hien = val.get("hien_thi")
            if hien is None:
                errs.append(f"VALUE là object không có hien_thi: {key}")
                return m.group(0)
            return str(hien)
        return str(val)

    def repl_table(m: re.Match) -> str:
        key = m.group(1).strip()
        fname = tables.get(key)
        if not fname:
            # cho phép {{TABLE:3.1}} map sang bang-3-1.md theo quy ước
            candidate = bundle / f"bang-{key.replace('.', '-')}.md"
            if candidate.is_file():
                return candidate.read_text(encoding="utf-8").rstrip()
            errs.append(f"TABLE không có trong results.json: {key}")
            return m.group(0)
        path = bundle / fname
        if not path.is_file():
            errs.append(f"Thiếu file bảng: {path}")
            return m.group(0)
        return path.read_text(encoding="utf-8").rstrip()

    out = VALUE_RE.sub(repl_value, text)
    out = TABLE_RE.sub(repl_table, out)
    return out, errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", type=Path, default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--allow-empty",
        action="store_true",
        help="Cho phép không có data_version (stub template) — bỏ qua inject",
    )
    args = ap.parse_args()

    text = args.input.read_text(encoding="utf-8")
    has_tokens = bool(TABLE_RE.search(text) or VALUE_RE.search(text))
    dv, bundle = load_binding()

    if not has_tokens:
        if args.output and not args.dry_run:
            args.output.write_text(text, encoding="utf-8")
        print("Không có token — bỏ qua")
        return 0

    if dv is None or bundle is None:
        if args.allow_empty:
            print("data_version=null — giữ nguyên token (--allow-empty)")
            if args.output and not args.dry_run:
                args.output.write_text(text, encoding="utf-8")
            return 0
        print("ERR: có token nhưng manuscript_binding.data_version=null", file=sys.stderr)
        return 1

    try:
        results = load_results(bundle)
    except FileNotFoundError as exc:
        print(f"ERR: {exc}", file=sys.stderr)
        return 1

    if results.get("data_version") and results.get("data_version") != dv:
        print(
            f"ERR: results.json data_version={results.get('data_version')} ≠ binding {dv}",
            file=sys.stderr,
        )
        return 1

    out, errs = inject(text, results, bundle)
    for e in errs:
        print(f"ERR: {e}", file=sys.stderr)
    if errs:
        return 1

    if args.dry_run:
        print(f"DRY-RUN OK — sẽ inject từ {bundle}")
        return 0

    dest = args.output or args.input
    dest.write_text(out if out.endswith("\n") else out + "\n", encoding="utf-8")
    print(f"Injected → {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
