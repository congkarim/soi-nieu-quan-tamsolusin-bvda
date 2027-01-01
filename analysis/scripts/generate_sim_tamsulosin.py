#!/usr/bin/env python3
"""Sinh CSV mô phỏng thực hành trình bày cho đề tài tamsulosin.

Dữ liệu đầu ra là SIM: không phải người bệnh thật, không phải tỷ lệ nghiên cứu,
không dùng để kết luận. CSV ghi vào data/sim/ và không commit.

Không chạy phân tích, không tính p-value.

Ví dụ:
  python3 analysis/scripts/generate_sim_tamsulosin.py --seed 2027010118 --n 20 \\
    --out data/sim/tamsulosin-sim-v1.6.csv

Không ghi đè sim-v1.0 đến sim-v1.4.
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
DEFAULT_OUT = ROOT / "data" / "sim" / "tamsulosin-sim-v1.6.csv"
SIM_LABEL = "SIM"
PROTECTED_OUT = {
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.0.csv").resolve(),
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.1.csv").resolve(),
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.2.csv").resolve(),
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.3.csv").resolve(),
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.4.csv").resolve(),
    (ROOT / "data" / "sim" / "tamsulosin-sim-v1.5.csv").resolve(),
}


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


def _fmt_mm(value: float) -> str:
    return f"{value:.1f}"


def sinh_kich_thuoc_axb(rng: np.random.Generator, max_lo: float, max_hi: float) -> dict[str, object]:
    """Sinh CT dạng A × B cho SIM. Không lấy trung bình.

    Đường kính lớn nhất nằm trong [max_lo, max_hi]. Chiều rộng nhỏ hơn chiều dài.
    Thứ tự trên mô tả nguyên bản được xáo để giữ đúng văn bản A × B.
    """
    dai = round(float(rng.uniform(max_lo, max_hi)), 1)
    # Chiều rộng nhỏ hơn chiều dài ít nhất 0,3 mm, không dưới 1,5 mm.
    rong_hi = max(1.5, round(dai - 0.3, 1))
    rong_lo = min(rong_hi, max(1.5, round(dai * 0.45, 1)))
    rong = round(float(rng.uniform(rong_lo, rong_hi)), 1)
    if rong >= dai:
        rong = round(max(1.5, dai - 0.3), 1)
    a, b = (dai, rong) if bool(rng.integers(0, 2)) else (rong, dai)
    return {
        "nguyen_ban": f"{_fmt_mm(a)} × {_fmt_mm(b)}",
        "dai": dai,
        "rong": rong,
        "max": max(dai, rong),
    }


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
        size0_ct = sinh_kich_thuoc_axb(rng, 3.0, 9.5)
        size0 = float(size0_ct["max"])
        start = start0 + timedelta(days=int(rng.integers(0, 200)))
        side = str(rng.choice(["trai", "phai"]))
        doan_luc_chon = str(rng.choice(["doan_chau", "doan_sat_bang_quang"]))
        # Khoảng giả định chỉ để thực hành cột SIM. Không phải giá trị Bệnh viện Đa khoa Đông Anh.
        # Không dùng để phân loại suy thận.
        creat0 = int(np.clip(np.rint(rng.normal(78, 12)), 45, 120))
        creat1 = int(np.clip(creat0 + int(rng.integers(-8, 9)), 45, 125))
        analgesic = bool(rng.random() < 0.5)
        # Xác suất giả định — chỉ để có nhánh báo sớm / chưa báo và CT còn sỏi trên bản SIM.
        reported_early = bool(rng.random() < 0.45)
        report_day: date | None = None
        early = reported_early
        stop_early = 1 if reported_early else 0
        if reported_early:
            report_offset = int(rng.integers(4, 30))
            report_day = start + timedelta(days=report_offset)
            ct_date = report_day  # CT ngay khi báo
            ct_clear_flag = bool(rng.random() < 0.65)
        else:
            ct_date = start + timedelta(days=30)
            ct_clear_flag = bool(rng.random() < 0.35)
        passed = ct_clear_flag
        day_out: date | None = ct_date if passed else None
        days: int | None = (ct_date - start).days if passed else None
        remain_loc = ""
        size1_ct: dict[str, object] | None = None
        change_seg = ""
        change_size: float | None = None
        ct_clear: int | str = 1 if passed else 0
        ct_day = _iso(ct_date)
        if not passed:
            remain_loc = str(rng.choice(["doan_xa", "doan_gan"]))
            size1_ct = sinh_kich_thuoc_axb(rng, 2.0, 9.5)
            size1 = float(size1_ct["max"])
            change_seg = "giu_doan_xa" if remain_loc == "doan_xa" else "chuyen_doan_gan"
            change_size = round(size1 - size0, 1)
        # Bản SIM thực hành không đưa sỏi hai bên và không đưa lần đặt thứ 3.
        switch_third = 0
        count_end = ct_date
        n_days = (count_end - start).days + 1
        if n_days < 1:
            raise SystemExit("Khoảng đếm Voltaren không hợp lệ")
        voltaren = 0
        if analgesic:
            for _day in range(n_days):
                voltaren += int(rng.choice([0, 1, 2], p=[0.55, 0.35, 0.10]))
            if voltaren == 0:
                voltaren = 1
            if voltaren > 2 * n_days:
                raise SystemExit("Số lần đặt Voltaren vượt tối đa 2 lần mỗi ngày")
        rows.append(
            {
                "ma_nc": f"SIM-{i:03d}",
                "nhan_du_lieu": SIM_LABEL,
                "tuoi_nam": age,
                "gioi": sex,
                "ben_soi": side,
                "doan_soi_luc_chon": doan_luc_chon,
                "soi_nq_doan_xa": 1,
                "kich_thuoc_ct_luc_chon_nguyen_ban": size0_ct["nguyen_ban"],
                "chieu_dai_soi_luc_chon_mm": size0_ct["dai"],
                "chieu_rong_soi_luc_chon_mm": size0_ct["rong"],
                "duong_kinh_lon_nhat_luc_chon_mm": size0_ct["max"],
                "co_soi_luc_chon_mm": size0_ct["max"],
                "ct_khong_can_quang_luc_chon": 1,
                "creatinin_luc_chon_umol_l": creat0,
                "tc_chon_soi_doan_xa_duoi_10mm": 1,
                "tc_chon_tuoi_tren_18": 1,
                "tc_chon_con_chi_dinh_noi_khoa": 1,
                "tc_chon_dung_tamsulosin": 1,
                "tc_chon_dieu_tri_bvda": 1,
                "tc_loai_chi_dinh_lay_soi": 0,
                "tc_loai_nhiem_khuan_hoac_dau_hoac_than": 0,
                "tc_loai_soi_khong_dat": 0,
                "tc_loai_chong_chi_dinh_thuoc": 0,
                "tc_loai_soi_hai_ben": 0,
                "dung_tamsulosin_0_4mg": 1,
                "harnal_ocas_sang_truoc_an": 1,
                "dung_giam_dau_khi_dau": int(voltaren > 0),
                "so_lan_dat_voltaren": voltaren,
                "chuyen_ngoai_khoa_dat_voltaren_lan_3": switch_third,
                "ngay_dung_dem_giam_dau": _iso(count_end),
                "dung_thuoc_ho_tro_dao_thai_soi_khac": 0,
                "ngay_bat_dau_tamsulosin": _iso(start),
                "soi_ra_truoc_het_1_thang": int(early),
                "ngay_bao_soi_ra": _iso(report_day) if report_day else "",
                "ngay_soi_ra": _iso(day_out) if day_out else "",
                "da_dung_tamsulosin_khi_soi_ra": stop_early,
                "ngay_ct_sau_1_thang": ct_day,
                "creatinin_ngay_ct_ket_cuc_umol_l": creat1,
                "ct_sau_1_thang_khong_con_soi_nq": ct_clear,
                "soi_da_ra": int(passed),
                "vi_tri_soi_con_lai": remain_loc,
                "kich_thuoc_ct_sau_theo_doi_nguyen_ban": "" if size1_ct is None else size1_ct["nguyen_ban"],
                "chieu_dai_soi_sau_theo_doi_mm": "" if size1_ct is None else size1_ct["dai"],
                "chieu_rong_soi_sau_theo_doi_mm": "" if size1_ct is None else size1_ct["rong"],
                "duong_kinh_lon_nhat_sau_theo_doi_mm": "" if size1_ct is None else size1_ct["max"],
                "co_soi_sau_theo_doi_mm": "" if size1_ct is None else size1_ct["max"],
                "thay_doi_doan": change_seg,
                "thay_doi_co_mm": "" if change_size is None else change_size,
                "so_ngay_den_khi_soi_ra": "" if days is None else days,
            }
        )
    for row in rows:
        if int(row["soi_da_ra"]) == 1:
            if not row["ngay_ct_sau_1_thang"] or int(row["ct_sau_1_thang_khong_con_soi_nq"]) != 1:
                raise SystemExit("Dòng đã ra thiếu CT xác nhận")
            if row["ngay_soi_ra"] != row["ngay_ct_sau_1_thang"]:
                raise SystemExit("Ngày đã ra phải bằng ngày CT xác nhận")
        if row["ngay_bao_soi_ra"] and not row["ngay_ct_sau_1_thang"] and int(row["soi_da_ra"]) == 1:
            raise SystemExit("Báo ra nhưng không có CT thì không ghi đã ra")
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh CSV SIM thực hành trình bày")
    ap.add_argument("--seed", type=int, default=2027010118)
    ap.add_argument(
        "--n",
        type=int,
        default=20,
        help="Số dòng SIM thực hành; không phải cỡ mẫu nghiên cứu",
    )
    ap.add_argument("--dict", dest="dict_path", type=Path, default=DEFAULT_DICT)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    out_resolved = args.out if args.out.is_absolute() else (ROOT / args.out)
    if out_resolved.resolve() in PROTECTED_OUT:
        raise SystemExit(f"Không ghi đè bản SIM lịch sử: {args.out}")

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
