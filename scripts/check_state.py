#!/usr/bin/env python3
"""Kiểm tra .ai/state.yaml (ADR-028/029).

Chế độ:
  python3 scripts/check_state.py           # kiểm tra; tự ghi STALE nếu checksum lệch
  python3 scripts/check_state.py --dry-run # chỉ báo, không ghi file

Thoát 0 nếu PASS; 1 nếu FAIL (schema / STALE khi build yêu cầu / depends_on).
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Thiếu PyYAML. Cài: pip install PyYAML", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".ai" / "state.yaml"

PHASES = ("A", "B", "C", "D", "E", "F")
LOCK_STATUSES = {"OPEN", "LOCKED", "STALE"}
PHASE_STATUSES = {
    "TODO",
    "PLANNING",
    "DOING",
    "VERIFYING",
    "DONE",
    "HANDOFF",
    "BLOCKED",
    "WAITING",
}
PROFILES = {"SIM", "REAL", "PRE_DATA", "FINAL_REAL_DATA"}


def sha256_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state() -> dict:
    if not STATE_PATH.is_file():
        raise FileNotFoundError(f"Thiếu {STATE_PATH}")
    with STATE_PATH.open(encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError("state.yaml không phải mapping")
    return data


def save_state(data: dict) -> None:
    with STATE_PATH.open("w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False, default_flow_style=False)


def validate_schema(state: dict) -> list[str]:
    errs: list[str] = []
    if state.get("os_version") != "2.0.0":
        errs.append(f"os_version kỳ vọng '2.0.0', gặp {state.get('os_version')!r}")
    ap = state.get("active_phase")
    if ap is not None and ap not in PHASES:
        errs.append(f"active_phase không hợp lệ: {ap!r}")
    phases = state.get("phases") or {}
    for p in PHASES:
        if p not in phases:
            errs.append(f"thiếu phases.{p}")
            continue
        st = (phases[p] or {}).get("status")
        if st not in PHASE_STATUSES:
            errs.append(f"phases.{p}.status không hợp lệ: {st!r}")
    locks = state.get("locks") or {}
    for name in ("variables", "sim", "real"):
        if name not in locks:
            errs.append(f"thiếu locks.{name}")
            continue
        st = (locks[name] or {}).get("status")
        if st not in LOCK_STATUSES:
            errs.append(f"locks.{name}.status không hợp lệ: {st!r}")
    binding = state.get("manuscript_binding") or {}
    prof = binding.get("profile")
    if prof not in PROFILES:
        errs.append(f"manuscript_binding.profile không hợp lệ: {prof!r}")
    return errs


def refresh_stale(state: dict) -> list[str]:
    """So checksum; đặt STALE; trả về danh sách cảnh báo."""
    notes: list[str] = []
    locks = state.setdefault("locks", {})

    def check_lock(key: str) -> None:
        lock = locks.get(key) or {}
        if lock.get("status") != "LOCKED":
            return
        src = lock.get("source")
        expected = lock.get("sha256")
        if not src or not expected:
            notes.append(f"locks.{key}: LOCKED nhưng thiếu source/sha256 → STALE")
            lock["status"] = "STALE"
            locks[key] = lock
            return
        path = ROOT / src
        actual = sha256_file(path)
        if actual is None:
            notes.append(f"locks.{key}: không tìm thấy {src} → STALE")
            lock["status"] = "STALE"
        elif actual != expected:
            notes.append(f"locks.{key}: checksum lệch ({src}) → STALE")
            lock["status"] = "STALE"
        locks[key] = lock

    check_lock("variables")
    check_lock("sim")
    check_lock("real")

    # depends_on
    sim = locks.get("sim") or {}
    var = locks.get("variables") or {}
    if sim.get("status") == "LOCKED" and sim.get("depends_on"):
        if var.get("version") != sim.get("depends_on") or var.get("status") != "LOCKED":
            notes.append("locks.sim.depends_on không khớp LOCK-VAR → STALE")
            sim["status"] = "STALE"
            locks["sim"] = sim

    real = locks.get("real") or {}
    if real.get("status") == "LOCKED" and real.get("depends_on"):
        if var.get("version") != real.get("depends_on") or var.get("status") != "LOCKED":
            notes.append("locks.real.depends_on không khớp LOCK-VAR → STALE")
            real["status"] = "STALE"
            locks["real"] = real

    return notes


def profile_gates(state: dict) -> list[str]:
    """Cảnh báo cứng khi profile yêu cầu khóa mà khóa STALE/OPEN không đủ."""
    errs: list[str] = []
    binding = state.get("manuscript_binding") or {}
    profile = binding.get("profile")
    locks = state.get("locks") or {}
    # Alias
    if profile in ("PRE_DATA", "SIM"):
        need = "sim"
        label = "SIM"
    elif profile in ("FINAL_REAL_DATA", "REAL"):
        need = "real"
        label = "REAL"
    else:
        return errs

    # Template sạch: data_version null + lock OPEN → cho phép build stub (không có số liệu)
    data_version = binding.get("data_version")
    lock = locks.get(need) or {}
    status = lock.get("status")
    if data_version is None and status == "OPEN":
        return errs  # stub OK
    if status == "STALE":
        errs.append(f"Profile {label}: locks.{need} đang STALE — không được build bản nộp")
    if data_version is not None and status == "OPEN":
        errs.append(f"Profile {label}: có data_version={data_version} nhưng locks.{need}=OPEN")
    if data_version is not None and status == "LOCKED":
        if lock.get("version") != data_version:
            errs.append(
                f"manuscript_binding.data_version={data_version} ≠ locks.{need}.version={lock.get('version')}"
            )
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm tra .ai/state.yaml")
    ap.add_argument("--dry-run", action="store_true", help="Không ghi STALE vào file")
    ap.add_argument(
        "--strict-build",
        action="store_true",
        help="Fail nếu profile gates không đạt (dùng trong build)",
    )
    args = ap.parse_args()

    try:
        state = load_state()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    schema_errs = validate_schema(state)
    notes = refresh_stale(state)
    gate_errs = profile_gates(state) if args.strict_build else []

    if notes and not args.dry_run:
        save_state(state)
        print("Đã cập nhật STALE trong .ai/state.yaml")

    for n in notes:
        print(f"NOTE: {n}")
    for e in schema_errs + gate_errs:
        print(f"ERR: {e}", file=sys.stderr)

    if schema_errs or gate_errs:
        print("Status: FAIL")
        return 1
    print("Status: PASS")
    print(f"active_phase={state.get('active_phase')!r} profile={state.get('manuscript_binding', {}).get('profile')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
