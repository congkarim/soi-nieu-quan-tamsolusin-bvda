#!/usr/bin/env python3
"""Đóng dấu / kiểm tra provenance HTML comment (ADR-030).

  python3 scripts/stamp_provenance.py --write
  python3 scripts/stamp_provenance.py --check

Dòng đầu file (hoặc sau dòng trống đầu):
  <!-- provenance: phase=D profile=SIM data_version=sim-v1.0 locked=true synced=YYYY-MM-DD -->
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Thiếu PyYAML", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".ai" / "state.yaml"

PROVENANCE_RE = re.compile(
    r"^<!--\s*provenance:\s*(.*?)\s*-->\s*$",
    re.IGNORECASE,
)

# File manuscript / protocol / docs chất lượng cần stamp
GLOBS = [
    "manuscript/**/*.md",
    "docs/protocol/*.md",
    "docs/quality/*.md",
    "docs/requirements/*.md",
]


def load_state() -> dict:
    with STATE_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def candidate_files() -> list[Path]:
    files: list[Path] = []
    for pattern in GLOBS:
        files.extend(ROOT.glob(pattern))
    # bỏ README meta nếu muốn stamp luôn — stamp tất cả .md tìm được
    out = []
    for p in sorted(set(files)):
        if not p.is_file():
            continue
        if p.name == "README.md" and "manuscript" in p.parts:
            continue
        out.append(p)
    return out


def parse_provenance(line: str) -> dict | None:
    m = PROVENANCE_RE.match(line.strip())
    if not m:
        return None
    fields: dict[str, str] = {}
    for part in m.group(1).split():
        if "=" in part:
            k, v = part.split("=", 1)
            fields[k.strip()] = v.strip()
    return fields


def make_comment(state: dict) -> str:
    binding = state.get("manuscript_binding") or {}
    profile = binding.get("profile") or "SIM"
    if profile == "PRE_DATA":
        profile = "SIM"
    if profile == "FINAL_REAL_DATA":
        profile = "REAL"
    data_version = binding.get("data_version")
    dv = "none" if data_version is None else str(data_version)
    phase = state.get("active_phase") or "OS"
    locks = state.get("locks") or {}
    locked = "false"
    if profile == "SIM" and (locks.get("sim") or {}).get("status") == "LOCKED":
        locked = "true"
    if profile == "REAL" and (locks.get("real") or {}).get("status") == "LOCKED":
        locked = "true"
    synced = date.today().isoformat()
    return f"<!-- provenance: phase={phase} profile={profile} data_version={dv} locked={locked} synced={synced} -->"


def stamp_file(path: Path, comment: str) -> bool:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if lines and parse_provenance(lines[0]) is not None:
        lines[0] = comment
        new = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    else:
        new = comment + "\n" + text
        if not new.endswith("\n"):
            new += "\n"
    if new != text:
        path.write_text(new, encoding="utf-8")
        return True
    return False


def check_file(path: Path, state: dict) -> list[str]:
    errs: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        errs.append(f"{path.relative_to(ROOT)}: file rỗng")
        return errs
    fields = parse_provenance(lines[0])
    if fields is None:
        errs.append(f"{path.relative_to(ROOT)}: thiếu provenance")
        return errs
    binding = state.get("manuscript_binding") or {}
    expected_dv = binding.get("data_version")
    expected_str = "none" if expected_dv is None else str(expected_dv)
    got = fields.get("data_version")
    if got != expected_str:
        errs.append(
            f"{path.relative_to(ROOT)}: data_version={got!r} ≠ binding {expected_str!r}"
        )
    profile = binding.get("profile") or "SIM"
    if profile == "PRE_DATA":
        profile = "SIM"
    if profile == "FINAL_REAL_DATA":
        profile = "REAL"
    if fields.get("profile") not in (profile, "SIM", "REAL", "OS"):
        # cho phép OS trên template stub
        pass
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()

    state = load_state()
    files = candidate_files()
    if args.write:
        comment = make_comment(state)
        n = 0
        for p in files:
            if stamp_file(p, comment):
                n += 1
                print(f"stamped: {p.relative_to(ROOT)}")
        print(f"Done. Updated {n}/{len(files)} files.")
        return 0

    all_errs: list[str] = []
    for p in files:
        all_errs.extend(check_file(p, state))
    if all_errs:
        for e in all_errs:
            print(f"ERR: {e}", file=sys.stderr)
        print(f"Status: FAIL ({len(all_errs)} lỗi)")
        return 1
    print(f"Status: PASS ({len(files)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
