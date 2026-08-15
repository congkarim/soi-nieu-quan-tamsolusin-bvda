#!/usr/bin/env python3
"""Kiểm tra môi trường phân tích (P6-T1).

Chạy:
  python3 analysis/scripts/check_environment.py

Thoát 0 nếu đủ package cốt lõi; thoát 1 nếu thiếu.
Không đọc dữ liệu bệnh nhân; không ghi PHI.
"""

from __future__ import annotations

import importlib
import json
import platform
import sys
from datetime import date
from pathlib import Path

REQUIRED = [
    ("pandas", True),
    ("numpy", True),
    ("scipy", True),
    ("statsmodels", True),
    ("matplotlib", True),
]


def _pkg_version(name: str) -> str | None:
    try:
        mod = importlib.import_module(name)
    except Exception:
        return None
    return getattr(mod, "__version__", "unknown")


def main() -> int:
    rows = []
    missing = []
    for name, required in REQUIRED:
        ver = _pkg_version(name)
        ok = ver is not None
        rows.append({"package": name, "required": required, "ok": ok, "version": ver})
        if required and not ok:
            missing.append(name)

    report = {
        "check_date": date.today().isoformat(),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "executable": sys.executable,
        "packages": rows,
        "status": "PASS" if not missing else "FAIL",
        "missing": missing,
    }

    out_dir = Path(__file__).resolve().parents[1] / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "environment-check.json"
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Python: {report['python']}")
    print(f"Executable: {report['executable']}")
    for row in rows:
        mark = "OK" if row["ok"] else "MISSING"
        print(f"  {row['package']}: {mark}" + (f" ({row['version']})" if row["version"] else ""))
    print(f"Status: {report['status']}")
    print(f"Wrote: {out_path}")
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
