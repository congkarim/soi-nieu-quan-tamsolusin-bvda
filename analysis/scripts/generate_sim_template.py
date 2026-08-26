#!/usr/bin/env python3
"""Mẫu sinh dataset mô phỏng (Phase C) — topic-agnostic.

Sao chép và đổi tên theo đề tài (ví dụ generate_sim_<slug>.py).
Đọc dictionary YAML (nếu có) để lấy danh sách cột; ghi CSV vào data/sim/.
Không commit CSV mô phỏng trừ khi task cho phép rõ.

Ví dụ:
  python3 analysis/scripts/generate_sim_template.py --seed 20260826 --n 50 \\
    --out data/sim/demo-sim.csv
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT = ROOT / "data" / "sim" / "demo-sim.csv"
DEFAULT_DICT = ROOT / "data" / "dictionaries"


def _sha256_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def generate(seed: int, n: int) -> pd.DataFrame:
    """Sinh khung tối thiểu: id + nhóm + outcome nhị phân.

    Đề tài thật phải thay bằng logic khớp dictionary / protocol đã LOCK-VAR.
    """
    rng = np.random.default_rng(seed)
    groups = rng.choice(["A", "B"], size=n, p=[0.5, 0.5])
    # Xác suất thành công khác nhau giữa nhóm — chỉ để demo pipeline, không phải số liệu nghiên cứu
    p = np.where(groups == "A", 0.75, 0.45)
    outcome = (rng.random(n) < p).astype(int)
    return pd.DataFrame(
        {
            "id_nc": [f"SIM-{i:03d}" for i in range(1, n + 1)],
            "nhom_gan": groups,
            "thanh_cong": outcome,
            "tuoi": rng.integers(18, 80, size=n),
            "gioi": rng.choice(["nam", "nu"], size=n),
        }
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh CSV mô phỏng khung (template)")
    ap.add_argument("--seed", type=int, default=20260826)
    ap.add_argument("--n", type=int, default=50, help="Số dòng phân tích")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    df = generate(args.seed, args.n)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out, index=False)

    digest = _sha256_file(args.out)
    print(f"Wrote {args.out} (n={len(df)}, seed={args.seed})")
    print(f"sha256={digest}")
    print("Nhắc: đây là dữ liệu SIM — không dùng làm kết luận nghiên cứu.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
