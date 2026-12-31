#!/usr/bin/env python3
"""Phân tích mô tả bản SIM sim-v1.0 cho đề tài tamsulosin.

Chỉ đọc CSV đã LOCK-SIM. Không kiểm định so sánh. Không tính p-value.
Mọi bảng, hình và số là mô phỏng — không phải kết quả nghiên cứu thật.

Ví dụ:
  python3 analysis/scripts/analyze_sim_tamsulosin.py
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = ROOT / "data" / "sim" / "tamsulosin-sim-v1.0.csv"
DEFAULT_STATE = ROOT / ".ai" / "state.yaml"
DATA_VERSION = "sim-v1.0"
SIM_BANNER = (
    "> **SIM / mô phỏng:** Mọi số trong bảng và hình này lấy từ dữ liệu mô phỏng "
    "`sim-v1.0`. Không phải kết quả nghiên cứu thật. Không dùng để kết luận."
)

SKEW_FROM_CHART = {
    "tuoi_nam": True,
    "co_soi_luc_chon_mm": False,
    "so_ngay_den_khi_soi_ra": True,
    "co_soi_sau_theo_doi_mm": True,
    "thay_doi_co_mm": True,
}

TABLES = [
    ("3.1", "bang-3-1-tuoi-gioi.md", "Bảng 3.1. Phân bố tuổi và giới của người bệnh sỏi niệu quản đoạn xa dùng tamsulosin 0,4 mg/ngày — dữ liệu SIM / mô phỏng, thời điểm chọn vào"),
    ("3.2", "bang-3-2-co-soi-luc-chon.md", "Bảng 3.2. Cỡ sỏi lúc chọn trên CT tiết niệu không cản quang ở người bệnh sỏi niệu quản đoạn xa — dữ liệu SIM / mô phỏng, thời điểm chọn vào"),
    ("3.3", "bang-3-3-tang-co-soi.md", "Bảng 3.3. Phân tầng cỡ sỏi lúc chọn dưới 5 mm và từ 5 mm đến dưới 10 mm — dữ liệu SIM / mô phỏng, thời điểm chọn vào"),
    ("3.4", "bang-3-4-tieu-chuan-chon.md", "Bảng 3.4. Tiêu chuẩn chọn của người bệnh sỏi niệu quản đoạn xa dùng tamsulosin — dữ liệu SIM / mô phỏng, thời điểm chọn vào"),
    ("3.5", "bang-3-5-tieu-chuan-loai.md", "Bảng 3.5. Tiêu chuẩn loại của người bệnh sỏi niệu quản đoạn xa dùng tamsulosin — dữ liệu SIM / mô phỏng, thời điểm chọn vào"),
    ("3.6", "bang-3-6-can-thiep.md", "Bảng 3.6. Can thiệp tamsulosin 0,4 mg/ngày dạng Harnal Ocas ở người bệnh sỏi niệu quản đoạn xa — dữ liệu SIM / mô phỏng, trong 1 tháng điều trị"),
    ("3.7", "bang-3-7-giam-dau.md", "Bảng 3.7. Dùng thuốc giảm đau khi đau ở người bệnh sỏi niệu quản đoạn xa dùng tamsulosin — dữ liệu SIM / mô phỏng, trong thời gian theo dõi"),
    ("3.8", "bang-3-8-soi-da-ra.md", "Bảng 3.8. Sỏi niệu quản đã ra sau dùng tamsulosin 0,4 mg/ngày — dữ liệu SIM / mô phỏng, trong 1 tháng"),
    ("3.9", "bang-3-9-soi-da-ra-theo-gioi.md", "Bảng 3.9. Sỏi niệu quản đã ra theo giới — dữ liệu SIM / mô phỏng, trong 1 tháng dùng tamsulosin"),
    ("3.10", "bang-3-10-soi-da-ra-theo-co.md", "Bảng 3.10. Sỏi niệu quản đã ra theo tầng cỡ sỏi lúc chọn — dữ liệu SIM / mô phỏng, trong 1 tháng dùng tamsulosin"),
    ("3.11", "bang-3-11-soi-ra-som.md", "Bảng 3.11. Sỏi ra trước hết 1 tháng và dừng tamsulosin — dữ liệu SIM / mô phỏng, trước ngày thứ 30"),
    ("3.12", "bang-3-12-so-ngay-soi-ra.md", "Bảng 3.12. Số ngày từ lúc bắt đầu tamsulosin đến khi sỏi ra — dữ liệu SIM / mô phỏng, ở người có sỏi đã ra"),
    ("3.13", "bang-3-13-tang-so-ngay.md", "Bảng 3.13. Phân tầng số ngày đến khi sỏi ra trong 14 ngày đầu và từ ngày 15 đến hết 1 tháng — dữ liệu SIM / mô phỏng, ở người có sỏi đã ra"),
    ("3.14", "bang-3-14-vi-tri-soi-chua-ra.md", "Bảng 3.14. Vị trí sỏi còn lại trên CT tiết niệu không cản quang — dữ liệu SIM / mô phỏng, sau 1 tháng, ở người sỏi chưa ra"),
    ("3.15", "bang-3-15-doi-doan.md", "Bảng 3.15. Thay đổi đoạn gần–đoạn xa khi sỏi chưa ra — dữ liệu SIM / mô phỏng, sau 1 tháng dùng tamsulosin"),
    ("3.16", "bang-3-16-co-soi-chua-ra.md", "Bảng 3.16. Cỡ sỏi còn lại trên CT tiết niệu không cản quang — dữ liệu SIM / mô phỏng, sau 1 tháng, ở người sỏi chưa ra"),
    ("3.17", "bang-3-17-doi-co.md", "Bảng 3.17. Thay đổi cỡ sỏi khi chưa ra so với lúc chọn — dữ liệu SIM / mô phỏng, sau 1 tháng trên CT tiết niệu không cản quang"),
]
STRATUM_NOTE = (
    "Đếm mô tả trong từng tầng của bản SIM. Không so sánh giữa các tầng. "
    "Không phải kết quả nghiên cứu thật."
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_lock(csv_path: Path) -> None:
    with DEFAULT_STATE.open(encoding="utf-8") as f:
        state = yaml.safe_load(f)
    sim = (state.get("locks") or {}).get("sim") or {}
    var = (state.get("locks") or {}).get("variables") or {}
    if sim.get("status") != "LOCKED" or var.get("status") != "LOCKED":
        raise SystemExit("LOCK-VAR hoặc LOCK-SIM chưa LOCKED")
    if sim.get("version") != DATA_VERSION:
        raise SystemExit(f"LOCK-SIM version {sim.get('version')!r} ≠ {DATA_VERSION}")
    if sha256_file(csv_path) != sim.get("sha256"):
        raise SystemExit("Checksum CSV lệch LOCK-SIM")
    if sim.get("depends_on") != var.get("version"):
        raise SystemExit("LOCK-SIM depends_on không khớp LOCK-VAR")


def fmt_num(x: float, digits: int = 1) -> str:
    return f"{x:.{digits}f}"


def summarize_continuous(series: pd.Series, skewed: bool) -> dict:
    s = pd.to_numeric(series, errors="coerce").dropna()
    n = int(s.shape[0])
    if n == 0:
        return {"n": 0, "phuong_phap": None, "tom_tat": "SIM không có dòng"}
    q1 = float(s.quantile(0.25))
    q3 = float(s.quantile(0.75))
    out = {
        "n": n,
        "min": float(s.min()),
        "max": float(s.max()),
        "mean": float(s.mean()),
        "sd": float(s.std(ddof=1)) if n > 1 else 0.0,
        "median": float(s.median()),
        "q1": q1,
        "q3": q3,
        "bieu_do_lech": skewed,
        "phuong_phap": "trung_vi" if skewed else "trung_binh_do_lech_chuan",
    }
    if skewed:
        out["tom_tat"] = (
            f"SIM trung vị {fmt_num(out['median'])} "
            f"(khoảng tứ phân vị {fmt_num(q1)}–{fmt_num(q3)})"
        )
    else:
        out["tom_tat"] = f"SIM trung bình {fmt_num(out['mean'])} ± {fmt_num(out['sd'])}"
    return out


def n_pct(k: int, n: int) -> str:
    if n == 0:
        return "SIM 0/0"
    return f"SIM {k}/{n} ({fmt_num(100.0 * k / n)}%)"


def save_hist(series: pd.Series, title: str, xlabel: str, path: Path) -> None:
    s = pd.to_numeric(series, errors="coerce").dropna()
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    ax.hist(s, bins=min(8, max(4, int(np.sqrt(len(s)) + 1))), color="#4C78A8", edgecolor="white")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Số dòng SIM")
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def save_bar(labels: list[str], values: list[int], title: str, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    ax.bar(labels, values, color="#4C78A8")
    ax.set_title(title)
    ax.set_ylabel("Số dòng SIM")
    for i, v in enumerate(values):
        ax.text(i, v, str(v), ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def md_table(title: str, headers: list[str], rows: list[list[str]], note: str | None = None) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows]
    parts = [f"# {title}", "", SIM_BANNER, "", line, sep, *body, ""]
    if note:
        parts.extend([note, ""])
    return "\n".join(parts)


def write_text(path: Path, text: str) -> None:
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def yn_rows(df: pd.DataFrame, col: str, yes_label: str, no_label: str) -> list[list[str]]:
    n = int(len(df))
    yes = int((df[col] == 1).sum())
    no = n - yes
    return [
        [yes_label, n_pct(yes, n), "SIM / mô phỏng"],
        [no_label, n_pct(no, n), "SIM / mô phỏng"],
        ["Tổng", n_pct(n, n), "SIM / mô phỏng"],
    ]


def analyze(df: pd.DataFrame, out_dir: Path) -> dict:
    if not (df["nhan_du_lieu"] == "SIM").all():
        raise SystemExit("CSV có dòng không gắn nhãn SIM")
    n = int(len(df))
    passed = df[df["soi_da_ra"] == 1].copy()
    unpassed = df[df["soi_da_ra"] == 0].copy()
    n_pass = int(len(passed))
    n_fail = int(len(unpassed))

    tuoi = summarize_continuous(df["tuoi_nam"], SKEW_FROM_CHART["tuoi_nam"])
    co0 = summarize_continuous(df["co_soi_luc_chon_mm"], SKEW_FROM_CHART["co_soi_luc_chon_mm"])
    ngay = summarize_continuous(passed["so_ngay_den_khi_soi_ra"], SKEW_FROM_CHART["so_ngay_den_khi_soi_ra"])
    co1 = summarize_continuous(unpassed["co_soi_sau_theo_doi_mm"], SKEW_FROM_CHART["co_soi_sau_theo_doi_mm"])
    dco = summarize_continuous(unpassed["thay_doi_co_mm"], SKEW_FROM_CHART["thay_doi_co_mm"])
    co0_fail = summarize_continuous(unpassed["co_soi_luc_chon_mm"], SKEW_FROM_CHART["co_soi_luc_chon_mm"])

    n_nam = int((df["gioi"] == "nam").sum())
    n_nu = int((df["gioi"] == "nu").sum())
    n_age_le40 = int((df["tuoi_nam"] <= 40).sum())
    n_age_41_60 = int(((df["tuoi_nam"] >= 41) & (df["tuoi_nam"] <= 60)).sum())
    n_age_ge61 = int((df["tuoi_nam"] >= 61).sum())
    n_lt5 = int((df["co_soi_luc_chon_mm"] < 5).sum())
    n_ge5 = int((df["co_soi_luc_chon_mm"] >= 5).sum())
    n_giam_dau = int((df["dung_giam_dau_khi_dau"] == 1).sum())
    n_early = int((df["soi_ra_truoc_het_1_thang"] == 1).sum())
    n_stop = int((df["da_dung_tamsulosin_khi_soi_ra"] == 1).sum())
    n_day_le14 = int((passed["so_ngay_den_khi_soi_ra"] <= 14).sum())
    n_day_15_30 = int((passed["so_ngay_den_khi_soi_ra"] >= 15).sum())
    n_con_xa = int((unpassed["vi_tri_soi_con_lai"] == "doan_xa").sum())
    n_con_gan = int((unpassed["vi_tri_soi_con_lai"] == "doan_gan").sum())
    n_giu_xa = int((unpassed["thay_doi_doan"] == "giu_doan_xa").sum())
    n_gan = int((unpassed["thay_doi_doan"] == "chuyen_doan_gan").sum())
    dsize = pd.to_numeric(unpassed["thay_doi_co_mm"], errors="coerce")
    n_giam_co = int((dsize < 0).sum())
    n_tang_co = int((dsize > 0).sum())
    n_giu_co = int((dsize == 0).sum())

    def pass_in(mask: pd.Series) -> tuple[int, int]:
        sub = df[mask]
        return int((sub["soi_da_ra"] == 1).sum()), int(len(sub))

    p_nam, n_nam_s = pass_in(df["gioi"] == "nam")
    p_nu, n_nu_s = pass_in(df["gioi"] == "nu")
    p_lt5, n_lt5_s = pass_in(df["co_soi_luc_chon_mm"] < 5)
    p_ge5, n_ge5_s = pass_in(df["co_soi_luc_chon_mm"] >= 5)

    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("bang-*.md"):
        old.unlink()

    titles = {k: t for k, _, t in TABLES}
    files = {k: f for k, f, _ in TABLES}

    tables_body = {
        "3.1": md_table(
            titles["3.1"],
            ["Đặc điểm", "Tóm tắt SIM / mô phỏng", "Nhãn"],
            [
                ["Số dòng phân tích", f"SIM n = {n} (không phải cỡ mẫu nghiên cứu)", "SIM / mô phỏng"],
                ["Tuổi, năm tròn", tuoi["tom_tat"], "SIM / mô phỏng"],
                ["Tuổi nhỏ nhất – lớn nhất", f"SIM {fmt_num(tuoi['min'], 0)}–{fmt_num(tuoi['max'], 0)}", "SIM / mô phỏng"],
                ["Tuổi 19–40 năm", n_pct(n_age_le40, n), "SIM / mô phỏng"],
                ["Tuổi 41–60 năm", n_pct(n_age_41_60, n), "SIM / mô phỏng"],
                ["Tuổi ≥ 61 năm", n_pct(n_age_ge61, n), "SIM / mô phỏng"],
                ["Giới nam", n_pct(n_nam, n), "SIM / mô phỏng"],
                ["Giới nữ", n_pct(n_nu, n), "SIM / mô phỏng"],
            ],
        ),
        "3.2": md_table(
            titles["3.2"],
            ["Chỉ số cỡ sỏi", "Tóm tắt SIM / mô phỏng", "Nhãn"],
            [
                ["Số dòng", f"SIM n = {n}", "SIM / mô phỏng"],
                ["Cỡ sỏi lúc chọn, mm", co0["tom_tat"], "SIM / mô phỏng"],
                ["Nhỏ nhất – lớn nhất", f"SIM {fmt_num(co0['min'])}–{fmt_num(co0['max'])} mm", "SIM / mô phỏng"],
                ["CT tiết niệu không cản quang lúc chọn", n_pct(int((df['ct_khong_can_quang_luc_chon'] == 1).sum()), n), "SIM / mô phỏng"],
            ],
        ),
        "3.3": md_table(
            titles["3.3"],
            ["Tầng cỡ sỏi lúc chọn", "Số lượng và tỷ lệ SIM", "Nhãn"],
            [
                ["Dưới 5 mm", n_pct(n_lt5, n), "SIM / mô phỏng"],
                ["Từ 5 mm đến dưới 10 mm", n_pct(n_ge5, n), "SIM / mô phỏng"],
                ["Tổng", n_pct(n, n), "SIM / mô phỏng"],
            ],
        ),
        "3.4": md_table(
            titles["3.4"],
            ["Tiêu chuẩn chọn", "Đạt tiêu chuẩn SIM", "Nhãn"],
            [
                ["Sỏi niệu quản đoạn xa, cỡ dưới 10 mm trên CT không cản quang", n_pct(int((df["tc_chon_soi_doan_xa_duoi_10mm"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Tuổi trên 18", n_pct(int((df["tc_chon_tuoi_tren_18"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Còn chỉ định điều trị nội khoa", n_pct(int((df["tc_chon_con_chi_dinh_noi_khoa"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng", n_pct(int((df["tc_chon_dung_tamsulosin"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Điều trị tại Bệnh viện Đa khoa Đông Anh trong 01/2026–08/2027", n_pct(int((df["tc_chon_dieu_tri_bvda"] == 1).sum()), n), "SIM / mô phỏng"],
            ],
        ),
        "3.5": md_table(
            titles["3.5"],
            ["Tiêu chuẩn loại", "Có tiêu chuẩn loại SIM", "Nhãn"],
            [
                ["Có chỉ định lấy sỏi", n_pct(int((df["tc_loai_chi_dinh_lay_soi"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Nhiễm khuẩn tiết niệu, đau không kiểm soát, hoặc thận xấu đi", n_pct(int((df["tc_loai_nhiem_khuan_hoac_dau_hoac_than"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Sỏi từ 10 mm trở lên hoặc không phải đoạn xa", n_pct(int((df["tc_loai_soi_khong_dat"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Quá mẫn tamsulosin, hạ huyết áp tư thế, hoặc suy gan nặng", n_pct(int((df["tc_loai_chong_chi_dinh_thuoc"] == 1).sum()), n), "SIM / mô phỏng"],
            ],
        ),
        "3.6": md_table(
            titles["3.6"],
            ["Can thiệp", "Số lượng và tỷ lệ SIM", "Nhãn"],
            [
                ["Dùng tamsulosin 0,4 mg mỗi ngày", n_pct(int((df["dung_tamsulosin_0_4mg"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Harnal Ocas, một viên mỗi sáng trước ăn", n_pct(int((df["harnal_ocas_sang_truoc_an"] == 1).sum()), n), "SIM / mô phỏng"],
                ["Dùng thuốc hỗ trợ tống sỏi khác", n_pct(int((df["dung_thuoc_ho_tro_tong_soi_khac"] == 1).sum()), n), "SIM / mô phỏng"],
            ],
        ),
        "3.7": md_table(
            titles["3.7"],
            ["Thuốc giảm đau khi đau", "Số lượng và tỷ lệ SIM", "Nhãn"],
            yn_rows(df, "dung_giam_dau_khi_dau", "Có dùng giảm đau khi đau", "Không dùng giảm đau"),
        ),
        "3.8": md_table(
            titles["3.8"],
            ["Kết cục sỏi", "Số lượng và tỷ lệ SIM", "Nhãn"],
            [
                ["Sỏi đã ra", n_pct(n_pass, n), "SIM / mô phỏng"],
                ["Sỏi chưa ra", n_pct(n_fail, n), "SIM / mô phỏng"],
                ["Tổng", n_pct(n, n), "SIM / mô phỏng"],
            ],
        ),
        "3.9": md_table(
            titles["3.9"],
            ["Giới", "Sỏi đã ra / số dòng SIM trong tầng", "Nhãn"],
            [
                ["Nam", n_pct(p_nam, n_nam_s), "SIM / mô phỏng"],
                ["Nữ", n_pct(p_nu, n_nu_s), "SIM / mô phỏng"],
                ["Chung", n_pct(n_pass, n), "SIM / mô phỏng"],
            ],
            STRATUM_NOTE,
        ),
        "3.10": md_table(
            titles["3.10"],
            ["Tầng cỡ sỏi lúc chọn", "Sỏi đã ra / số dòng SIM trong tầng", "Nhãn"],
            [
                ["Dưới 5 mm", n_pct(p_lt5, n_lt5_s), "SIM / mô phỏng"],
                ["Từ 5 mm đến dưới 10 mm", n_pct(p_ge5, n_ge5_s), "SIM / mô phỏng"],
                ["Chung", n_pct(n_pass, n), "SIM / mô phỏng"],
            ],
            STRATUM_NOTE,
        ),
        "3.11": md_table(
            titles["3.11"],
            ["Sỏi ra sớm", "Số lượng và tỷ lệ SIM", "Nhãn"],
            [
                ["Sỏi ra trước hết 1 tháng, trên toàn bộ dòng SIM", n_pct(n_early, n), "SIM / mô phỏng"],
                ["Sỏi ra trước hết 1 tháng, trong số sỏi đã ra", n_pct(int((passed["soi_ra_truoc_het_1_thang"] == 1).sum()), n_pass), "SIM / mô phỏng"],
                ["Đã dừng tamsulosin khi sỏi ra sớm", n_pct(n_stop, n), "SIM / mô phỏng"],
            ],
        ),
        "3.12": md_table(
            titles["3.12"],
            ["Chỉ số", "Tóm tắt SIM / mô phỏng", "Nhãn"],
            [
                ["Số dòng sỏi đã ra", f"SIM n = {n_pass}", "SIM / mô phỏng"],
                ["Số ngày đến khi sỏi ra", ngay["tom_tat"], "SIM / mô phỏng"],
                ["Nhỏ nhất – lớn nhất", f"SIM {fmt_num(ngay['min'], 0)}–{fmt_num(ngay['max'], 0)} ngày", "SIM / mô phỏng"],
            ],
        ),
        "3.13": md_table(
            titles["3.13"],
            ["Tầng thời gian", "Số lượng và tỷ lệ SIM trong số sỏi đã ra", "Nhãn"],
            [
                ["Trong 14 ngày đầu", n_pct(n_day_le14, n_pass), "SIM / mô phỏng"],
                ["Từ ngày 15 đến hết 1 tháng", n_pct(n_day_15_30, n_pass), "SIM / mô phỏng"],
                ["Tổng sỏi đã ra", n_pct(n_pass, n_pass), "SIM / mô phỏng"],
            ],
            STRATUM_NOTE,
        ),
        "3.14": md_table(
            titles["3.14"],
            ["Vị trí sỏi còn lại", "Số lượng và tỷ lệ SIM trong số sỏi chưa ra", "Nhãn"],
            [
                ["Đoạn xa", n_pct(n_con_xa, n_fail), "SIM / mô phỏng"],
                ["Đoạn gần", n_pct(n_con_gan, n_fail), "SIM / mô phỏng"],
                ["Tổng sỏi chưa ra", n_pct(n_fail, n_fail), "SIM / mô phỏng"],
            ],
        ),
        "3.15": md_table(
            titles["3.15"],
            ["Thay đổi đoạn", "Số lượng và tỷ lệ SIM trong số sỏi chưa ra", "Nhãn"],
            [
                ["Giữ đoạn xa", n_pct(n_giu_xa, n_fail), "SIM / mô phỏng"],
                ["Chuyển sang đoạn gần", n_pct(n_gan, n_fail), "SIM / mô phỏng"],
                ["Tổng sỏi chưa ra", n_pct(n_fail, n_fail), "SIM / mô phỏng"],
            ],
        ),
        "3.16": md_table(
            titles["3.16"],
            ["Chỉ số", "Tóm tắt SIM / mô phỏng", "Nhãn"],
            [
                ["Số dòng sỏi chưa ra", f"SIM n = {n_fail}", "SIM / mô phỏng"],
                ["Cỡ sỏi lúc chọn ở nhóm chưa ra, mm", co0_fail["tom_tat"], "SIM / mô phỏng"],
                ["Cỡ sỏi sau theo dõi, mm", co1["tom_tat"], "SIM / mô phỏng"],
                ["Nhỏ nhất – lớn nhất sau theo dõi", f"SIM {fmt_num(co1['min'])}–{fmt_num(co1['max'])} mm", "SIM / mô phỏng"],
            ],
        ),
        "3.17": md_table(
            titles["3.17"],
            ["Thay đổi cỡ", "Tóm tắt SIM / mô phỏng", "Nhãn"],
            [
                ["Thay đổi cỡ, mm", dco["tom_tat"], "SIM / mô phỏng"],
                ["Cỡ giảm", n_pct(n_giam_co, n_fail), "SIM / mô phỏng"],
                ["Cỡ không đổi", n_pct(n_giu_co, n_fail), "SIM / mô phỏng"],
                ["Cỡ tăng", n_pct(n_tang_co, n_fail), "SIM / mô phỏng"],
                ["Nhỏ nhất – lớn nhất của thay đổi", f"SIM {fmt_num(dco['min'])}–{fmt_num(dco['max'])} mm", "SIM / mô phỏng"],
            ],
        ),
    }

    for key, fname, _title in TABLES:
        write_text(out_dir / fname, tables_body[key])

    save_hist(df["tuoi_nam"], "SIM / mô phỏng — Tuổi năm tròn, lúc chọn vào", "Tuổi (năm tròn)", out_dir / "hinh-3-1-tuoi.png")
    save_bar(["Nam (SIM)", "Nữ (SIM)"], [n_nam, n_nu], "SIM / mô phỏng — Giới, lúc chọn vào", out_dir / "hinh-3-2-gioi.png")
    save_hist(df["co_soi_luc_chon_mm"], "SIM / mô phỏng — Cỡ sỏi lúc chọn trên CT không cản quang (mm)", "Cỡ sỏi (mm)", out_dir / "hinh-3-3-co-soi-luc-chon.png")
    save_bar(["Đã ra (SIM)", "Chưa ra (SIM)"], [n_pass, n_fail], "SIM / mô phỏng — Sỏi đã ra trong 1 tháng dùng tamsulosin", out_dir / "hinh-3-4-soi-da-ra.png")
    save_hist(passed["so_ngay_den_khi_soi_ra"], "SIM / mô phỏng — Số ngày đến khi sỏi ra", "Số ngày", out_dir / "hinh-3-5-so-ngay-soi-ra.png")
    save_bar(["Giữ đoạn xa (SIM)", "Chuyển đoạn gần (SIM)"], [n_giu_xa, n_gan], "SIM / mô phỏng — Đổi đoạn khi sỏi chưa ra, sau 1 tháng", out_dir / "hinh-3-6-doi-doan.png")
    save_hist(unpassed["co_soi_sau_theo_doi_mm"], "SIM / mô phỏng — Cỡ sỏi còn lại sau 1 tháng (mm)", "Cỡ sỏi (mm)", out_dir / "hinh-3-7-co-soi-sau.png")
    save_hist(unpassed["thay_doi_co_mm"], "SIM / mô phỏng — Thay đổi cỡ sỏi khi chưa ra (mm)", "Thay đổi cỡ (mm)", out_dir / "hinh-3-8-doi-co.png")
    save_bar(["Có giảm đau (SIM)", "Không giảm đau (SIM)"], [n_giam_dau, n - n_giam_dau], "SIM / mô phỏng — Giảm đau khi đau trong theo dõi", out_dir / "hinh-3-9-giam-dau.png")
    save_bar(["Ra trước 1 tháng (SIM)", "Không ra sớm (SIM)"], [n_early, n - n_early], "SIM / mô phỏng — Sỏi ra trước hết 1 tháng", out_dir / "hinh-3-10-soi-ra-som.png")

    results = {
        "data_version": DATA_VERSION,
        "profile": "SIM",
        "nhan": "SIM / mô phỏng",
        "canh_bao": "Toàn bộ số liệu là mô phỏng. Không phải kết quả nghiên cứu thật. Không có p-value.",
        "source": "data/sim/tamsulosin-sim-v1.0.csv",
        "seed": 20261231,
        "n_sim": n,
        "n_sim_khong_phai_co_mau_nghien_cuu": True,
        "analyzed_on": date.today().isoformat(),
        "khong_kiem_dinh_so_sanh": True,
        "so_bang": len(TABLES),
        "table_titles": {k: t for k, _, t in TABLES},
        "values": {
            "n_sim": n,
            "nen.tuoi": tuoi,
            "nen.co_soi_luc_chon_mm": co0,
            "ket_cuc.soi_da_ra.n": n_pass,
            "ket_cuc.soi_chua_ra.n": n_fail,
            "ket_cuc.soi_ra_som.n": n_early,
            "ket_cuc.so_ngay_den_khi_soi_ra": ngay,
            "chua_ra.co_soi_sau_mm": co1,
            "chua_ra.thay_doi_co_mm": dco,
        },
        "tables": files,
        "figures": {
            "3.1": "hinh-3-1-tuoi.png",
            "3.2": "hinh-3-2-gioi.png",
            "3.3": "hinh-3-3-co-soi-luc-chon.png",
            "3.4": "hinh-3-4-soi-da-ra.png",
            "3.5": "hinh-3-5-so-ngay-soi-ra.png",
            "3.6": "hinh-3-6-doi-doan.png",
            "3.7": "hinh-3-7-co-soi-sau.png",
            "3.8": "hinh-3-8-doi-co.png",
            "3.9": "hinh-3-9-giam-dau.png",
            "3.10": "hinh-3-10-soi-ra-som.png",
        },
        "phan_bo_theo_bieu_do": SKEW_FROM_CHART,
    }
    write_text(out_dir / "results.json", json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    return results


def write_report(results: dict, out_dir: Path) -> Path:
    report = ROOT / "analysis" / "reports" / "C-T5-bang-ket-qua-sim.md"
    lines = [
        "# C-T5 — Bảng kết quả mô phỏng",
        "",
        SIM_BANNER,
        "",
        f"- Nguồn khóa: `{results['source']}`",
        f"- Seed: `{results['seed']}`; `n_sim`: **SIM {results['n_sim']}** — không phải cỡ mẫu nghiên cứu",
        "- Không kiểm định so sánh. Không có p-value.",
        f"- Số bảng: {results['so_bang']}",
        "- Bảng theo tầng chỉ là đếm mô tả SIM. Không so sánh giữa các tầng.",
        "- Không trình bày tỷ lệ SIM như kết quả nghiên cứu thật.",
        "",
        "## Danh mục bảng",
        "",
    ]
    for key, fname, title in TABLES:
        lines.append(f"- Bảng {key}. {title} — `analysis/outputs/sim-v1.0/{fname}`")
    lines += ["", "## Nội dung bảng", ""]
    for key, fname, title in TABLES:
        lines.append(f"## Bảng {key}. {title}")
        lines.append("")
        lines.append((out_dir / fname).read_text(encoding="utf-8"))
    write_text(report, "\n".join(lines))
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description="Phân tích mô tả CSV SIM đã khóa")
    ap.add_argument("--in", dest="infile", type=Path, default=DEFAULT_CSV)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "analysis" / "outputs" / DATA_VERSION)
    args = ap.parse_args()
    verify_lock(args.infile)
    df = pd.read_csv(args.infile)
    results = analyze(df, args.out_dir)
    report = write_report(results, args.out_dir)
    print("CẢNH BÁO: mọi số là SIM / mô phỏng — không phải kết quả nghiên cứu thật.")
    print(f"Wrote {results['so_bang']} tables to {args.out_dir}")
    print(f"Wrote {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
