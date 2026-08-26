#!/usr/bin/env python3
"""Khóa / mở khóa biến số, SIM, REAL (ADR-029).

  python3 scripts/lock_data.py variables --source data/dictionaries/x.yaml --version var-v1.0
  python3 scripts/lock_data.py sim --source data/sim/x.csv --version sim-v1.0 --seed 20260826 --n 50
  python3 scripts/lock_data.py real --source data/processed/x.csv --version real-v1.0
  python3 scripts/lock_data.py unlock variables|sim|real
  python3 scripts/lock_data.py stale variables|sim|real
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Thiếu PyYAML", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".ai" / "state.yaml"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state() -> dict:
    with STATE_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def save_state(state: dict) -> None:
    with STATE_PATH.open("w", encoding="utf-8") as f:
        yaml.safe_dump(state, f, allow_unicode=True, sort_keys=False, default_flow_style=False)


def mark_stale_dependents(state: dict, which: str) -> None:
    locks = state.setdefault("locks", {})
    if which == "variables":
        for dep in ("sim", "real"):
            lock = locks.get(dep) or {}
            if lock.get("status") == "LOCKED":
                lock["status"] = "STALE"
                locks[dep] = lock
                print(f"→ locks.{dep} = STALE (phụ thuộc variables)")


def cmd_lock(args: argparse.Namespace) -> int:
    state = load_state()
    locks = state.setdefault("locks", {})
    src = Path(args.source)
    if not src.is_file():
        # cho phép đường dẫn tương đối repo
        src = ROOT / args.source
    if not src.is_file():
        print(f"Không tìm thấy file: {args.source}", file=sys.stderr)
        return 1
    rel = str(src.relative_to(ROOT)) if src.is_absolute() else args.source
    digest = sha256_file(src)
    lock = locks.get(args.target) or {}
    lock["status"] = "LOCKED"
    lock["version"] = args.version
    lock["source"] = rel
    lock["sha256"] = digest
    if args.target == "sim":
        lock["seed"] = args.seed
        lock["n_analytic"] = args.n
        var_ver = (locks.get("variables") or {}).get("version")
        if (locks.get("variables") or {}).get("status") != "LOCKED":
            print("Cảnh báo: LOCK-VAR chưa LOCKED — vẫn khóa SIM nhưng depends_on có thể fail check.", file=sys.stderr)
        lock["depends_on"] = args.depends_on or var_ver
    if args.target == "real":
        var_ver = (locks.get("variables") or {}).get("version")
        lock["depends_on"] = args.depends_on or var_ver
    if args.target == "variables":
        mark_stale_dependents(state, "variables")
    locks[args.target] = lock
    # đồng bộ binding nếu khóa sim/real
    binding = state.setdefault("manuscript_binding", {})
    if args.target == "sim" and binding.get("profile") in (None, "SIM", "PRE_DATA"):
        binding["profile"] = "SIM"
        binding["data_version"] = args.version
    if args.target == "real" and binding.get("profile") in ("REAL", "FINAL_REAL_DATA"):
        binding["data_version"] = args.version
    save_state(state)
    print(f"LOCKED {args.target}: version={args.version} source={rel} sha256={digest[:12]}…")
    return 0


def cmd_set_status(args: argparse.Namespace, status: str) -> int:
    state = load_state()
    locks = state.setdefault("locks", {})
    lock = locks.get(args.target) or {}
    lock["status"] = status
    locks[args.target] = lock
    if status == "OPEN" and args.target == "variables":
        mark_stale_dependents(state, "variables")
    save_state(state)
    print(f"{status} locks.{args.target}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Khóa dữ liệu Phase C")
    sub = ap.add_subparsers(dest="cmd", required=True)

    lock_p = sub.add_parser("variables", help="Khóa dictionary")
    lock_p.add_argument("--source", required=True)
    lock_p.add_argument("--version", required=True)

    sim_p = sub.add_parser("sim", help="Khóa data sim")
    sim_p.add_argument("--source", required=True)
    sim_p.add_argument("--version", required=True)
    sim_p.add_argument("--seed", type=int, default=None)
    sim_p.add_argument("--n", type=int, default=None)
    sim_p.add_argument("--depends-on", default=None)

    real_p = sub.add_parser("real", help="Khóa data thật")
    real_p.add_argument("--source", required=True)
    real_p.add_argument("--version", required=True)
    real_p.add_argument("--depends-on", default=None)

    un = sub.add_parser("unlock")
    un.add_argument("target", choices=["variables", "sim", "real"])

    st = sub.add_parser("stale")
    st.add_argument("target", choices=["variables", "sim", "real"])

    args = ap.parse_args()
    if args.cmd in ("variables", "sim", "real"):
        args.target = args.cmd
        return cmd_lock(args)
    if args.cmd == "unlock":
        return cmd_set_status(args, "OPEN")
    if args.cmd == "stale":
        return cmd_set_status(args, "STALE")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
