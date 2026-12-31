#!/usr/bin/env python3
"""Sinh CSV mô phỏng thực hành trình bày cho đề tài tamsulosin.

Dữ liệu đầu ra là SIM: không phải người bệnh thật, không phải tỷ lệ nghiên cứu,
không dùng để kết luận. CSV ghi vào data/sim/ và không commit.

Không chạy phân tích, không tính p-value.

Ví dụ:
  python3 analysis/scripts/generate_sim_tamsulosin.py --seed 20261231 --n 20 \\
    --out data/sim/tamsulosin-sim-v1.0.csv
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DICT = ROOT / "data" / "dictionaries" / "bien-so-tamsulosin.yaml"
DEFAULT_OUT = ROOT / "data" / "sim" / "tamsulosin-sim-v1.0.csv"
SIM_LABEL = "SIM"


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_columns(dict_path: Path) -> list[str]:
    data = yaml.safe_load(dict_path.read_text(encoding="utf-8"))
    cols = data.get("cot_csv_thu_tu")
    if not cols:
        raise SystemExit(f"Dictionary thiếu cot_csv_thu_tu: {dict_path}")
    return list(cols)


def _iso(d: date) -> str:
    return d.isoformat()


def generate_rows(seed: int, n: int) -> list[dict[str, object]]:
    """Sinh dòng SIM với xác suất giả định chỉ để thực hành cột.

    Các xác suất trong hàm này không lấy từ số liệu Bệnh viện Đa khoa Đông Anh
    và không được đọc như tỷ lệ đào thải thật.
    """
    rng = np.random.default_rng(seed)
    start0 = date(2026, 1, 15)
    rows: list[dict[str, object]] = []
    for i in range(1, n + 1):
        age = int(rng.integers(19, 81))
        sex = str(rng.choice(["nam", "nu"]))
        size0 = round(float(rng.uniform(3.0, 9.5)), 1)
        start = start0 + timedelta(days=int(rng.integers(0, 200)))
        # Xác suất giả định 0,5 — chỉ để có cả hai nhánh kết cục trên bản SIM.
        passed = bool(rng.random() < 0.5)
        analgesic = bool(rng.random() < 0.5)
        early = False
        day_out: date | None = None
        days: int | None = None
        remain_loc = ""
        size1: float | None = None
        change_seg = ""
        change_size: float | None = None
        stop_early = 0
        ct_clear: int | str = ""
        ct_day = ""
        if passed:
            days = int(rng.integers(3, 31))
            day_out = start + timedelta(days=days)
            early = days < 30
            stop_early = 1 if early else 0
            # Sỏi đã ra: không bắt buộc CT sau 1 tháng.
        else:
            remain_loc = str(rng.choice(["doan_xa", "doan_gan"]))
            size1 = round(float(rng.uniform(2.0, 9.5)), 1)
            change_seg = "giu_doan_xa" if remain_loc == "doan_xa" else "chuyen_doan_gan"
            change_size = round(size1 - size0, 1)
            ct_day = _iso(start + timedelta(days=30))
            ct_clear = 0
        rows.append(
            {
                "ma_nc": f"SIM-{i:03d}",
                "nhan_du_lieu": SIM_LABEL,
                "tuoi_nam": age,
                "gioi": sex,
                "soi_nq_doan_xa": 1,
                "kich_thuoc_ct_luc_chon_nguyen_ban": str(size0),
                "chieu_dai_soi_luc_chon_mm": "",
                "chieu_rong_soi_luc_chon_mm": "",
                "duong_kinh_lon_nhat_luc_chon_mm": size0,
                "co_soi_luc_chon_mm": size0,
                "ct_khong_can_quang_luc_chon": 1,
                "tc_chon_soi_doan_xa_duoi_10mm": 1,
                "tc_chon_tuoi_tren_18": 1,
                "tc_chon_con_chi_dinh_noi_khoa": 1,
                "tc_chon_dung_tamsulosin": 1,
                "tc_chon_dieu_tri_bvda": 1,
                "tc_loai_chi_dinh_lay_soi": 0,
                "tc_loai_nhiem_khuan_hoac_dau_hoac_than": 0,
                "tc_loai_soi_khong_dat": 0,
                "tc_loai_chong_chi_dinh_thuoc": 0,
                "dung_tamsulosin_0_4mg": 1,
                "harnal_ocas_sang_truoc_an": 1,
                "dung_giam_dau_khi_dau": int(analgesic),
                "dung_thuoc_ho_tro_tong_soi_khac": 0,
                "ngay_bat_dau_tamsulosin": _iso(start),
                "soi_ra_truoc_het_1_thang": int(early),
                "ngay_soi_ra": _iso(day_out) if day_out else "",
                "da_dung_tamsulosin_khi_soi_ra": stop_early,
                "ngay_ct_sau_1_thang": ct_day,
                "ct_sau_1_thang_khong_con_soi_nq": ct_clear,
                "soi_da_ra": int(passed),
                "vi_tri_soi_con_lai": remain_loc,
                "kich_thuoc_ct_sau_theo_doi_nguyen_ban": "" if size1 is None else str(size1),
                "chieu_dai_soi_sau_theo_doi_mm": "",
                "chieu_rong_soi_sau_theo_doi_mm": "",
                "duong_kinh_lon_nhat_sau_theo_doi_mm": "" if size1 is None else size1,
                "co_soi_sau_theo_doi_mm": "" if size1 is None else size1,
                "thay_doi_doan": change_seg,
                "thay_doi_co_mm": "" if change_size is None else change_size,
                "so_ngay_den_khi_soi_ra": "" if days is None else days,
            }
        )
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh CSV SIM thực hành trình bày")
    ap.add_argument("--seed", type=int, default=20261231)
    ap.add_argument(
        "--n",
        type=int,
        default=20,
        help="Số dòng SIM thực hành; không phải cỡ mẫu nghiên cứu",
    )
    ap.add_argument("--dict", dest="dict_path", type=Path, default=DEFAULT_DICT)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    cols = load_columns(args.dict_path)
    rows = generate_rows(args.seed, args.n)
    missing = [c for c in cols if any(c not in row for row in rows)]
    extra = sorted({k for row in rows for k in row if k not in cols})
    if missing or extra:
        raise SystemExit(f"Cột lệch dictionary. thiếu={missing} thừa={extra}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)

    digest = _sha256_file(args.out)
    print("CẢNH BÁO: dữ liệu mô phỏng — không phải dữ liệu người bệnh thật.")
    print("Không dùng tỷ lệ trên file này làm kết quả nghiên cứu.")
    print(f"Wrote {args.out} (n_sim={len(rows)}, seed={args.seed}, nhan={SIM_LABEL})")
    print("n_sim không phải cỡ mẫu nghiên cứu; đề cương không tính cỡ mẫu.")
    print(f"sha256={digest}")
    print("CSV này là SIM. Không dùng làm kết luận nghiên cứu.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
