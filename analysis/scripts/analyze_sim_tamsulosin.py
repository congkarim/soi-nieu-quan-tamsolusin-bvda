#!/usr/bin/env python3
"""Phân tích mô tả bản SIM sim-v1.0 cho đề tài tamsulosin.

Chỉ đọc CSV đã LOCK-SIM. Không kiểm định so sánh. Không tính p-value.
Mọi số là mô phỏng — không phải kết quả nghiên cứu thật.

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
FOOTNOTE = (
    "Chú thích: Số liệu SIM / mô phỏng từ bộ `sim-v1.0`. "
    "n = 20 không phải cỡ mẫu nghiên cứu. "
    "Không kiểm định so sánh, không p-value, không khoảng tin cậy so sánh. "
    "Không dùng để kết luận."
)

# Quyết định lệch sau khi xem biểu đồ tần suất từng chuỗi.
# True = biểu đồ lệch, dùng trung vị (khoảng tứ phân vị).
SKEW = {
    "tuoi": True,
    "co0": False,
    "tuoi_nam": False,  # hai cụm, trung bình gần trung vị, không lệch một phía
    "tuoi_nu": True,
    "co_nam": True,
    "co_nu": True,
    "tuoi_19_40": False,
    "tuoi_41_60": True,
    "tuoi_ge61": False,
    "co_19_40": False,
    "co_41_60": True,
    "co_ge61": False,
    "co_lt5": True,  # lệch trái, dồn về 4,4–4,8 mm
    "co_ge5": False,  # trung bình gần trung vị, không lệch một phía
    "co_pass": True,  # hai cụm, không đối xứng
    "co_fail": False,
    "days": True,
    "days_lt5": True,
    "days_ge5": True,  # n = 3, ba giá trị trải rộng
    "co_sau": True,
    "dco": True,
    "co_sau_xa": True,
    "co_sau_gan": False,
    "dco_xa": False,
    "dco_gan": False,
    "co0_xa": True,  # hai cụm, khoảng trống giữa
    "co0_gan": False,
    "khoang": True,
    "khoang_pass": True,
}

TABLES = [
    ("3.1", "bang-3-1-tuoi-gioi.md", "Bảng 3.1. Đặc điểm tuổi và giới của người bệnh sỏi niệu quản đoạn xa tại thời điểm chọn vào"),
    ("3.2", "bang-3-2-co-soi-luc-chon.md", "Bảng 3.2. Cỡ sỏi lúc chọn trên CT tiết niệu không cản quang, gồm phân tầng dưới 5 mm và từ 5 mm đến dưới 10 mm"),
    ("3.3", "bang-3-3-tuoi-co-theo-gioi.md", "Bảng 3.3. Tuổi và cỡ sỏi lúc chọn theo giới ở người bệnh sỏi niệu quản đoạn xa"),
    ("3.4", "bang-3-4-tuoi-co-theo-nhom-tuoi.md", "Bảng 3.4. Tuổi và cỡ sỏi lúc chọn theo nhóm tuổi ở người bệnh sỏi niệu quản đoạn xa"),
    ("3.5", "bang-3-5-tuan-thu.md", "Bảng 3.5. Tuân thủ tiêu chuẩn chọn, tiêu chuẩn loại và cách dùng tamsulosin"),
    ("3.6", "bang-3-6-giam-dau.md", "Bảng 3.6. Dùng thuốc giảm đau khi đau trong thời gian theo dõi"),
    ("3.7", "bang-3-7-soi-da-ra.md", "Bảng 3.7. Sỏi niệu quản đã ra trong 1 tháng dùng tamsulosin"),
    ("3.8", "bang-3-8-soi-da-ra-theo-tuoi.md", "Bảng 3.8. Sỏi niệu quản đã ra theo nhóm tuổi trong 1 tháng dùng tamsulosin"),
    ("3.9", "bang-3-9-soi-da-ra-theo-gioi.md", "Bảng 3.9. Sỏi niệu quản đã ra theo giới trong 1 tháng dùng tamsulosin"),
    ("3.10", "bang-3-10-soi-da-ra-theo-co.md", "Bảng 3.10. Sỏi niệu quản đã ra theo tầng cỡ sỏi lúc chọn trong 1 tháng dùng tamsulosin"),
    ("3.11", "bang-3-11-soi-da-ra-theo-giam-dau.md", "Bảng 3.11. Sỏi niệu quản đã ra theo dùng giảm đau khi đau trong 1 tháng dùng tamsulosin"),
    ("3.12", "bang-3-12-co-soi-theo-ket-cuc.md", "Bảng 3.12. Cỡ sỏi lúc chọn ở nhóm sỏi đã ra và nhóm sỏi chưa ra"),
    ("3.13", "bang-3-13-so-ngay-soi-ra.md", "Bảng 3.13. Số ngày đến khi sỏi ra, chung và theo tầng cỡ sỏi lúc chọn"),
    ("3.14", "bang-3-14-moc-tich-luy.md", "Bảng 3.14. Phân bố thời điểm sỏi ra theo mốc tích lũy đến ngày 7, 14, 21 và 30"),
    ("3.15", "bang-3-15-soi-chua-ra-vi-tri.md", "Bảng 3.15. Vị trí sỏi còn lại và thay đổi đoạn ở nhóm sỏi chưa ra sau 1 tháng"),
    ("3.16", "bang-3-16-co-soi-chua-ra.md", "Bảng 3.16. Cỡ sỏi và thay đổi cỡ khi chưa ra, chung và theo vị trí còn lại"),
    ("3.17", "bang-3-17-ket-cuc-theo-co.md", "Bảng 3.17. Kết cục theo tầng cỡ sỏi lúc chọn: đã ra, còn đoạn xa, chuyển đoạn gần"),
    ("3.18", "bang-3-18-khoang-theo-doi.md", "Bảng 3.18. Khoảng theo dõi từ lúc bắt đầu thuốc đến khi sỏi ra hoặc đến ngày CT"),
]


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
    dict_path = ROOT / "data" / "dictionaries" / "bien-so-tamsulosin.yaml"
    if sha256_file(dict_path) != var.get("sha256"):
        raise SystemExit("Checksum dictionary lệch LOCK-VAR")


def vn(x: float, digits: int = 1) -> str:
    return f"{x:.{digits}f}".replace(".", ",")


def pct(k: int, n: int) -> str:
    if n == 0:
        return "—"
    return vn(100.0 * k / n)


def n_mau(k: int, n: int) -> str:
    return f"{k}/{n}"


def summarize(series: pd.Series, key: str, min_max_digits: int = 1) -> dict:
    s = pd.to_numeric(series, errors="coerce").dropna()
    n = int(s.shape[0])
    skewed = bool(SKEW[key])
    if n == 0:
        return {"n": 0, "tom_tat": "—", "bieu_do_lech": skewed}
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
        out["tom_tat"] = f"{vn(out['median'])} ({vn(q1)}–{vn(q3)})"
        out["phuong_phap_chu"] = "Trung vị (khoảng tứ phân vị)"
    else:
        out["tom_tat"] = f"{vn(out['mean'])} ± {vn(out['sd'])}"
        out["phuong_phap_chu"] = "TB ± ĐLC"
    if min_max_digits == 0:
        out["min_max"] = f"{int(out['min'])}–{int(out['max'])}"
    else:
        out["min_max"] = f"{vn(out['min'], min_max_digits)}–{vn(out['max'], min_max_digits)}"
    return out


def md_table(title: str, headers: list[str], rows: list[list[str]], extra: str | None = None) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows]
    parts = [f"# {title}", "", line, sep, *body, ""]
    if extra:
        parts.extend([extra, ""])
    parts.extend([FOOTNOTE, ""])
    return "\n".join(parts)


def write_text(path: Path, text: str) -> None:
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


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


def age_group(age: pd.Series) -> pd.Series:
    out = pd.Series(index=age.index, dtype="object")
    out[age <= 40] = "19–40"
    out[(age >= 41) & (age <= 60)] = "41–60"
    out[age >= 61] = "≥ 61"
    return out


def size_group(size: pd.Series) -> pd.Series:
    return pd.Series(np.where(size < 5, "< 5 mm", "5 đến < 10 mm"), index=size.index)


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ngay_bd"] = pd.to_datetime(out["ngay_bat_dau_tamsulosin"])
    out["ngay_ra"] = pd.to_datetime(out["ngay_soi_ra"])
    out["ngay_ct"] = pd.to_datetime(out["ngay_ct_sau_1_thang"])
    out["ngay_moc"] = out["ngay_ra"].fillna(out["ngay_ct"])
    out["khoang_theo_doi"] = (out["ngay_moc"] - out["ngay_bd"]).dt.days
    out["nhom_tuoi"] = age_group(out["tuoi_nam"])
    out["tang_co"] = size_group(out["co_soi_luc_chon_mm"])
    return out


def stratum_outcome_rows(df: pd.DataFrame, col: str, order: list[tuple[str, str]]) -> list[list[str]]:
    rows = []
    for key, label in order:
        sub = df[df[col] == key]
        n = int(len(sub))
        k = int((sub["soi_da_ra"] == 1).sum())
        rows.append([label, str(n), n_mau(k, n), pct(k, n), n_mau(n - k, n), pct(n - k, n)])
    n = int(len(df))
    k = int((df["soi_da_ra"] == 1).sum())
    rows.append(["Chung", str(n), n_mau(k, n), pct(k, n), n_mau(n - k, n), pct(n - k, n)])
    return rows


def analyze(df: pd.DataFrame, out_dir: Path) -> dict:
    if not (df["nhan_du_lieu"] == "SIM").all():
        raise SystemExit("CSV có dòng không gắn nhãn SIM")
    df = prepare(df)
    n = int(len(df))
    passed = df[df["soi_da_ra"] == 1]
    unpassed = df[df["soi_da_ra"] == 0]
    n_pass = int(len(passed))
    n_fail = int(len(unpassed))
    xa = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_xa"]
    gan = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_gan"]

    tuoi = summarize(df["tuoi_nam"], "tuoi", min_max_digits=0)
    co0 = summarize(df["co_soi_luc_chon_mm"], "co0")
    days = summarize(passed["so_ngay_den_khi_soi_ra"], "days")
    days_lt5 = summarize(passed.loc[passed["tang_co"] == "< 5 mm", "so_ngay_den_khi_soi_ra"], "days_lt5")
    days_ge5 = summarize(passed.loc[passed["tang_co"] == "5 đến < 10 mm", "so_ngay_den_khi_soi_ra"], "days_ge5")
    khoang = summarize(df["khoang_theo_doi"], "khoang")
    khoang_pass = summarize(passed["khoang_theo_doi"], "khoang_pass")

    n_nam = int((df["gioi"] == "nam").sum())
    n_nu = int((df["gioi"] == "nu").sum())
    n_lt5 = int((df["tang_co"] == "< 5 mm").sum())
    n_ge5 = int((df["tang_co"] == "5 đến < 10 mm").sum())
    n_pain = int((df["dung_giam_dau_khi_dau"] == 1).sum())
    n_xa = int(len(xa))
    n_gan = int(len(gan))
    n_ct_fail = int(unpassed["ngay_ct"].notna().sum())
    n_ct_pass = int(passed["ngay_ct"].notna().sum())
    n_early = int((df["soi_ra_truoc_het_1_thang"] == 1).sum())
    n_stop = int((df["da_dung_tamsulosin_khi_soi_ra"] == 1).sum())

    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("bang-*.md"):
        old.unlink()

    titles = {k: t for k, _, t in TABLES}
    files = {k: f for k, f, _ in TABLES}

    age_rows = []
    for key, label in [("19–40", "19–40 năm"), ("41–60", "41–60 năm"), ("≥ 61", "≥ 61 năm")]:
        sub = df[df["nhom_tuoi"] == key]
        age_rows.append([label, str(len(sub)), n_mau(len(sub), n), pct(len(sub), n)])

    tables = {}
    tables["3.1"] = md_table(
        titles["3.1"],
        ["Đặc điểm", "n", "n/N", "%", "Tóm tắt"],
        [
            ["Tuổi, năm tròn", str(tuoi["n"]), n_mau(tuoi["n"], n), "—", f"{tuoi['phuong_phap_chu']}: {tuoi['tom_tat']}"],
            ["Tuổi nhỏ nhất–lớn nhất", str(tuoi["n"]), n_mau(tuoi["n"], n), "—", tuoi["min_max"]],
            *[[f"Nhóm {r[0]}", r[1], r[2], r[3], "—"] for r in age_rows],
            ["Giới nam", str(n_nam), n_mau(n_nam, n), pct(n_nam, n), "—"],
            ["Giới nữ", str(n_nu), n_mau(n_nu, n), pct(n_nu, n), "—"],
            ["Tổng số dòng", str(n), n_mau(n, n), pct(n, n), "—"],
        ],
        extra="Mẫu số N = 20 dòng SIM lúc chọn vào. Tuổi toàn mẫu dùng trung vị vì biểu đồ lệch.",
    )

    size_lt5 = df[df["tang_co"] == "< 5 mm"]
    size_ge5 = df[df["tang_co"] == "5 đến < 10 mm"]
    co_lt5 = summarize(size_lt5["co_soi_luc_chon_mm"], "co_lt5")
    co_ge5 = summarize(size_ge5["co_soi_luc_chon_mm"], "co_ge5")
    tables["3.2"] = md_table(
        titles["3.2"],
        ["Chỉ số", "n", "n/N", "%", "Tóm tắt cỡ, mm"],
        [
            ["Cỡ sỏi lúc chọn, toàn mẫu", str(n), n_mau(n, n), pct(n, n), f"{co0['phuong_phap_chu']}: {co0['tom_tat']}"],
            ["Nhỏ nhất–lớn nhất", str(n), n_mau(n, n), "—", co0["min_max"]],
            ["Đo trên CT tiết niệu không cản quang", str(int((df["ct_khong_can_quang_luc_chon"] == 1).sum())), n_mau(int((df["ct_khong_can_quang_luc_chon"] == 1).sum()), n), pct(int((df["ct_khong_can_quang_luc_chon"] == 1).sum()), n), "—"],
            ["Tầng dưới 5 mm", str(n_lt5), n_mau(n_lt5, n), pct(n_lt5, n), f"{co_lt5['phuong_phap_chu']}: {co_lt5['tom_tat']}"],
            ["Tầng từ 5 mm đến dưới 10 mm", str(n_ge5), n_mau(n_ge5, n), pct(n_ge5, n), f"{co_ge5['phuong_phap_chu']}: {co_ge5['tom_tat']}"],
        ],
        extra="Mẫu số N = 20 dòng SIM lúc chọn vào. Cỡ toàn mẫu dùng TB ± ĐLC vì biểu đồ không lệch. Tầng dưới 5 mm dùng trung vị vì biểu đồ lệch trái.",
    )

    sex_rows = []
    for gioi, label, tuoi_key, co_key in [
        ("nam", "Nam", "tuoi_nam", "co_nam"),
        ("nu", "Nữ", "tuoi_nu", "co_nu"),
    ]:
        sub = df[df["gioi"] == gioi]
        ns = int(len(sub))
        tsum = summarize(sub["tuoi_nam"], tuoi_key, min_max_digits=0)
        csum = summarize(sub["co_soi_luc_chon_mm"], co_key)
        k_lt5 = int((sub["tang_co"] == "< 5 mm").sum())
        sex_rows.append([
            label,
            str(ns),
            f"{tsum['phuong_phap_chu']}: {tsum['tom_tat']}",
            f"{csum['phuong_phap_chu']}: {csum['tom_tat']}",
            f"{n_mau(k_lt5, ns)} ({pct(k_lt5, ns)})",
            f"{n_mau(ns - k_lt5, ns)} ({pct(ns - k_lt5, ns)})",
        ])
    tables["3.3"] = md_table(
        titles["3.3"],
        ["Giới", "n", "Tuổi, năm tròn", "Cỡ sỏi lúc chọn, mm", "Cỡ < 5 mm, n/N (%)", "Cỡ 5 đến < 10 mm, n/N (%)"],
        sex_rows + [[
            "Chung",
            str(n),
            f"{tuoi['phuong_phap_chu']}: {tuoi['tom_tat']}",
            f"{co0['phuong_phap_chu']}: {co0['tom_tat']}",
            f"{n_mau(n_lt5, n)} ({pct(n_lt5, n)})",
            f"{n_mau(n_ge5, n)} ({pct(n_ge5, n)})",
        ]],
        extra="Chỉ đếm mô tả theo giới. Mẫu số N của mỗi hàng là số dòng trong giới đó. Không so sánh giữa nam và nữ.",
    )

    age_detail = []
    for key, label, tuoi_key, co_key in [
        ("19–40", "19–40 năm", "tuoi_19_40", "co_19_40"),
        ("41–60", "41–60 năm", "tuoi_41_60", "co_41_60"),
        ("≥ 61", "≥ 61 năm", "tuoi_ge61", "co_ge61"),
    ]:
        sub = df[df["nhom_tuoi"] == key]
        ns = int(len(sub))
        nam = int((sub["gioi"] == "nam").sum())
        tsum = summarize(sub["tuoi_nam"], tuoi_key, min_max_digits=0)
        csum = summarize(sub["co_soi_luc_chon_mm"], co_key)
        k_lt5 = int((sub["tang_co"] == "< 5 mm").sum())
        age_detail.append([
            label,
            str(ns),
            f"{n_mau(nam, ns)} ({pct(nam, ns)})",
            f"{n_mau(ns - nam, ns)} ({pct(ns - nam, ns)})",
            f"{tsum['phuong_phap_chu']}: {tsum['tom_tat']}",
            f"{csum['phuong_phap_chu']}: {csum['tom_tat']}",
            f"{n_mau(k_lt5, ns)} ({pct(k_lt5, ns)})",
        ])
    tables["3.4"] = md_table(
        titles["3.4"],
        ["Nhóm tuổi", "n", "Nam, n/N (%)", "Nữ, n/N (%)", "Tuổi", "Cỡ sỏi lúc chọn, mm", "Cỡ < 5 mm, n/N (%)"],
        age_detail,
        extra="Mẫu số N của mỗi hàng là số dòng trong nhóm tuổi đó. Nhóm tuổi chỉ dùng vì bản SIM có dòng ở cả ba nhóm.",
    )

    def flag_row(label: str, series: pd.Series, yes: int) -> list[str]:
        k = int((series == yes).sum())
        return [label, str(k), n_mau(k, n), pct(k, n)]

    tables["3.5"] = md_table(
        titles["3.5"],
        ["Nội dung tuân thủ", "n đạt hoặc có", "n/N", "%"],
        [
            flag_row("Đạt tiêu chuẩn chọn: sỏi đoạn xa dưới 10 mm trên CT không cản quang", df["tc_chon_soi_doan_xa_duoi_10mm"], 1),
            flag_row("Đạt tiêu chuẩn chọn: tuổi trên 18", df["tc_chon_tuoi_tren_18"], 1),
            flag_row("Đạt tiêu chuẩn chọn: còn chỉ định điều trị nội khoa", df["tc_chon_con_chi_dinh_noi_khoa"], 1),
            flag_row("Đạt tiêu chuẩn chọn: dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng", df["tc_chon_dung_tamsulosin"], 1),
            flag_row("Đạt tiêu chuẩn chọn: điều trị tại Bệnh viện Đa khoa Đông Anh 01/2026–08/2027", df["tc_chon_dieu_tri_bvda"], 1),
            flag_row("Có tiêu chuẩn loại: chỉ định lấy sỏi", df["tc_loai_chi_dinh_lay_soi"], 1),
            flag_row("Có tiêu chuẩn loại: nhiễm khuẩn, đau không kiểm soát, hoặc thận xấu đi", df["tc_loai_nhiem_khuan_hoac_dau_hoac_than"], 1),
            flag_row("Có tiêu chuẩn loại: sỏi từ 10 mm trở lên hoặc không phải đoạn xa", df["tc_loai_soi_khong_dat"], 1),
            flag_row("Có tiêu chuẩn loại: chống chỉ định thuốc", df["tc_loai_chong_chi_dinh_thuoc"], 1),
            flag_row("Dùng tamsulosin 0,4 mg mỗi ngày", df["dung_tamsulosin_0_4mg"], 1),
            flag_row("Harnal Ocas, một viên mỗi sáng trước ăn", df["harnal_ocas_sang_truoc_an"], 1),
            flag_row("Dùng thuốc hỗ trợ tống sỏi khác", df["dung_thuoc_ho_tro_tong_soi_khac"], 1),
        ],
        extra="Đây là bảng kiểm tra tuân thủ lúc chọn và trong điều trị, không phải kết cục. Mẫu số N = 20.",
    )

    pain_rows = [
        ["Có dùng giảm đau khi đau", str(n_pain), n_mau(n_pain, n), pct(n_pain, n)],
        ["Không dùng giảm đau", str(n - n_pain), n_mau(n - n_pain, n), pct(n - n_pain, n)],
    ]
    for gioi, label in [("nam", "Nam có dùng giảm đau"), ("nu", "Nữ có dùng giảm đau")]:
        sub = df[df["gioi"] == gioi]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        pain_rows.append([label, str(k), n_mau(k, len(sub)), pct(k, len(sub))])
    for key, label in [("19–40", "Nhóm 19–40 năm có dùng giảm đau"), ("41–60", "Nhóm 41–60 năm có dùng giảm đau"), ("≥ 61", "Nhóm ≥ 61 năm có dùng giảm đau")]:
        sub = df[df["nhom_tuoi"] == key]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        pain_rows.append([label, str(k), n_mau(k, len(sub)), pct(k, len(sub))])
    for key, label in [("< 5 mm", "Cỡ dưới 5 mm có dùng giảm đau"), ("5 đến < 10 mm", "Cỡ từ 5 mm đến dưới 10 mm có dùng giảm đau")]:
        sub = df[df["tang_co"] == key]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        pain_rows.append([label, str(k), n_mau(k, len(sub)), pct(k, len(sub))])
    tables["3.6"] = md_table(
        titles["3.6"],
        ["Dùng giảm đau khi đau", "n", "n/N", "%"],
        pain_rows,
        extra="Hàng toàn mẫu dùng mẫu số N = 20. Hàng theo giới, nhóm tuổi và tầng cỡ dùng mẫu số là số dòng trong tầng đó.",
    )

    tables["3.7"] = md_table(
        titles["3.7"],
        ["Kết cục trong 1 tháng", "n", "n/N", "%"],
        [
            ["Sỏi đã ra", str(n_pass), n_mau(n_pass, n), pct(n_pass, n)],
            ["Sỏi chưa ra", str(n_fail), n_mau(n_fail, n), pct(n_fail, n)],
            ["Sỏi ra trước hết 1 tháng", str(n_early), n_mau(n_early, n), pct(n_early, n)],
            ["Đã dừng tamsulosin khi sỏi ra sớm", str(n_stop), n_mau(n_stop, n), pct(n_stop, n)],
            ["Trong nhóm đã ra: ra trước hết 1 tháng", str(int((passed['soi_ra_truoc_het_1_thang']==1).sum())), n_mau(int((passed['soi_ra_truoc_het_1_thang']==1).sum()), n_pass), pct(int((passed['soi_ra_truoc_het_1_thang']==1).sum()), n_pass)],
            ["Trong nhóm đã ra: không chụp CT sau 1 tháng", str(n_pass - n_ct_pass), n_mau(n_pass - n_ct_pass, n_pass), pct(n_pass - n_ct_pass, n_pass)],
            ["Trong nhóm chưa ra: có CT tiết niệu không cản quang sau 1 tháng", str(n_ct_fail), n_mau(n_ct_fail, n_fail), pct(n_ct_fail, n_fail)],
            ["Trong nhóm chưa ra: CT còn sỏi niệu quản", str(int((unpassed['ct_sau_1_thang_khong_con_soi_nq']==0).sum())), n_mau(int((unpassed['ct_sau_1_thang_khong_con_soi_nq']==0).sum()), n_fail), pct(int((unpassed['ct_sau_1_thang_khong_con_soi_nq']==0).sum()), n_fail)],
            ["Tổng số dòng", str(n), n_mau(n, n), pct(n, n)],
        ],
        extra="Hàng toàn mẫu dùng mẫu số N = 20. Hàng trong nhóm đã ra dùng mẫu số 8. Hàng trong nhóm chưa ra dùng mẫu số 12. Sỏi đã ra ghi theo ngày người bệnh báo hoặc ngày khám khi ra sớm; CT sau 1 tháng không bắt buộc nếu sỏi đã ra.",
    )

    outcome_headers = ["Tầng", "n tầng", "Sỏi đã ra, n/N", "Sỏi đã ra, %", "Sỏi chưa ra, n/N", "Sỏi chưa ra, %"]
    tables["3.8"] = md_table(
        titles["3.8"],
        outcome_headers,
        stratum_outcome_rows(df, "nhom_tuoi", [("19–40", "19–40 năm"), ("41–60", "41–60 năm"), ("≥ 61", "≥ 61 năm")]),
        extra="Mẫu số N của mỗi hàng là số dòng trong nhóm tuổi đó. Chỉ đếm mô tả, không so sánh giữa các nhóm tuổi.",
    )
    tables["3.9"] = md_table(
        titles["3.9"],
        outcome_headers,
        stratum_outcome_rows(df, "gioi", [("nam", "Nam"), ("nu", "Nữ")]),
        extra="Mẫu số N của mỗi hàng là số dòng trong giới đó. Chỉ đếm mô tả, không so sánh giữa nam và nữ.",
    )
    tables["3.10"] = md_table(
        titles["3.10"],
        outcome_headers,
        stratum_outcome_rows(df, "tang_co", [("< 5 mm", "Dưới 5 mm"), ("5 đến < 10 mm", "Từ 5 mm đến dưới 10 mm")]),
        extra="Mẫu số N của mỗi hàng là số dòng trong tầng cỡ đó. Chỉ đếm mô tả, không so sánh giữa hai tầng cỡ.",
    )
    df = df.copy()
    df["tang_giam_dau"] = np.where(df["dung_giam_dau_khi_dau"] == 1, "Có giảm đau", "Không giảm đau")
    tables["3.11"] = md_table(
        titles["3.11"],
        outcome_headers,
        stratum_outcome_rows(df, "tang_giam_dau", [("Có giảm đau", "Có dùng giảm đau khi đau"), ("Không giảm đau", "Không dùng giảm đau")]),
        extra="Mẫu số N của mỗi hàng là số dòng trong tầng dùng giảm đau. Chỉ đếm mô tả, không so sánh giữa hai tầng.",
    )

    co_pass = summarize(passed["co_soi_luc_chon_mm"], "co_pass")
    co_fail = summarize(unpassed["co_soi_luc_chon_mm"], "co_fail")
    def size_outcome_row(label: str, sub: pd.DataFrame, summary: dict) -> list[str]:
        ns = int(len(sub))
        k = int((sub["tang_co"] == "< 5 mm").sum())
        return [
            label,
            str(ns),
            f"{summary['phuong_phap_chu']}: {summary['tom_tat']}",
            summary["min_max"],
            f"{n_mau(k, ns)} ({pct(k, ns)})",
            f"{n_mau(ns - k, ns)} ({pct(ns - k, ns)})",
        ]
    tables["3.12"] = md_table(
        titles["3.12"],
        ["Nhóm kết cục", "n", "Cỡ sỏi lúc chọn, mm", "Nhỏ nhất–lớn nhất, mm", "Cỡ < 5 mm, n/N (%)", "Cỡ 5 đến < 10 mm, n/N (%)"],
        [
            size_outcome_row("Sỏi đã ra", passed, co_pass),
            size_outcome_row("Sỏi chưa ra", unpassed, co_fail),
            size_outcome_row("Chung", df, co0),
        ],
        extra="Mẫu số N của mỗi hàng là số dòng trong nhóm kết cục đó. Chỉ mô tả cỡ lúc chọn theo nhóm, không so sánh.",
    )

    tables["3.13"] = md_table(
        titles["3.13"],
        ["Nhóm sỏi đã ra", "n", "Số ngày đến khi sỏi ra", "Nhỏ nhất–lớn nhất, ngày"],
        [
            ["Chung", str(days["n"]), f"{days['phuong_phap_chu']}: {days['tom_tat']}", days["min_max"]],
            ["Cỡ lúc chọn dưới 5 mm", str(days_lt5["n"]), f"{days_lt5['phuong_phap_chu']}: {days_lt5['tom_tat']}", days_lt5["min_max"]],
            ["Cỡ lúc chọn từ 5 mm đến dưới 10 mm", str(days_ge5["n"]), f"{days_ge5['phuong_phap_chu']}: {days_ge5['tom_tat']}", days_ge5["min_max"]],
        ],
        extra="Chỉ tính trên dòng sỏi đã ra. Mẫu số là số dòng đã ra trong từng nhóm. Biểu đồ số ngày lệch nên dùng trung vị.",
    )

    days_s = pd.to_numeric(passed["so_ngay_den_khi_soi_ra"], errors="coerce")
    cum_rows = []
    prev = 0
    for moc in (7, 14, 21, 30):
        k = int((days_s <= moc).sum())
        cum_rows.append([
            f"Đến ngày {moc}",
            str(k),
            n_mau(k, n),
            pct(k, n),
            n_mau(k, n_pass),
            pct(k, n_pass),
            str(k - prev),
        ])
        prev = k
    tables["3.14"] = md_table(
        titles["3.14"],
        ["Mốc", "Số sỏi đã ra tích lũy", "n/N toàn bộ", "% tích lũy trên N = 20", "n/N trong số đã ra", "% trong số đã ra", "Số mới ra trong khoảng"],
        cum_rows,
        extra="Mẫu số toàn bộ N = 20. Mẫu số trong số đã ra là 8. Số mới ra là hiệu giữa hai mốc liên tiếp; mốc ngày 7 lấy từ ngày 0.",
    )

    tables["3.15"] = md_table(
        titles["3.15"],
        ["Vị trí còn lại và thay đổi đoạn", "n", "n/N chưa ra", "% trong nhóm chưa ra", "n/N toàn bộ", "% trên N = 20"],
        [
            ["Còn đoạn xa, giữ đoạn xa", str(n_xa), n_mau(n_xa, n_fail), pct(n_xa, n_fail), n_mau(n_xa, n), pct(n_xa, n)],
            ["Chuyển sang đoạn gần", str(n_gan), n_mau(n_gan, n_fail), pct(n_gan, n_fail), n_mau(n_gan, n), pct(n_gan, n)],
            ["Tổng sỏi chưa ra", str(n_fail), n_mau(n_fail, n_fail), pct(n_fail, n_fail), n_mau(n_fail, n), pct(n_fail, n)],
            ["Sỏi đã ra, không áp dụng vị trí còn lại", str(n_pass), "—", "—", n_mau(n_pass, n), pct(n_pass, n)],
        ],
        extra="Lúc chọn, mọi dòng đều là sỏi đoạn xa. Vì vậy vị trí còn lại đoạn xa trùng với giữ đoạn xa, và đoạn gần trùng với chuyển đoạn gần. Hai biến được gộp một bảng, không tách thành hai bảng cùng phân bố. Mẫu số nhóm chưa ra là 12.",
    )

    def remain_row(label: str, sub: pd.DataFrame, key_base: str, key_sau: str, key_d: str) -> list[str]:
        ns = int(len(sub))
        base = summarize(sub["co_soi_luc_chon_mm"], key_base)
        sau = summarize(sub["co_soi_sau_theo_doi_mm"], key_sau)
        dlt = summarize(sub["thay_doi_co_mm"], key_d)
        giam = int((sub["thay_doi_co_mm"] < 0).sum())
        tang = int((sub["thay_doi_co_mm"] > 0).sum())
        giu = int((sub["thay_doi_co_mm"] == 0).sum())
        return [
            label,
            str(ns),
            f"{base['phuong_phap_chu']}: {base['tom_tat']}",
            f"{sau['phuong_phap_chu']}: {sau['tom_tat']}",
            f"{dlt['phuong_phap_chu']}: {dlt['tom_tat']}",
            f"{n_mau(giam, ns)} ({pct(giam, ns)})",
            f"{n_mau(giu, ns)} ({pct(giu, ns)})",
            f"{n_mau(tang, ns)} ({pct(tang, ns)})",
        ]

    tables["3.16"] = md_table(
        titles["3.16"],
        ["Nhóm chưa ra", "n", "Cỡ lúc chọn, mm", "Cỡ sau theo dõi, mm", "Thay đổi cỡ, mm", "Cỡ giảm, n/N (%)", "Không đổi, n/N (%)", "Cỡ tăng, n/N (%)"],
        [
            remain_row("Chung nhóm chưa ra", unpassed, "co_fail", "co_sau", "dco"),
            remain_row("Còn đoạn xa", xa, "co0_xa", "co_sau_xa", "dco_xa"),
            remain_row("Còn đoạn gần", gan, "co0_gan", "co_sau_gan", "dco_gan"),
        ],
        extra="Mẫu số N của mỗi hàng là số dòng trong nhóm vị trí đó. Cỡ và thay đổi cỡ đo trên CT tiết niệu không cản quang sau 1 tháng.",
    )

    ket_rows = []
    for key, label in [("< 5 mm", "Dưới 5 mm"), ("5 đến < 10 mm", "Từ 5 mm đến dưới 10 mm")]:
        sub = df[df["tang_co"] == key]
        ns = int(len(sub))
        k_pass = int((sub["soi_da_ra"] == 1).sum())
        k_xa = int(((sub["soi_da_ra"] == 0) & (sub["vi_tri_soi_con_lai"] == "doan_xa")).sum())
        k_gan = int(((sub["soi_da_ra"] == 0) & (sub["vi_tri_soi_con_lai"] == "doan_gan")).sum())
        ket_rows.append([
            label,
            str(ns),
            f"{n_mau(k_pass, ns)} ({pct(k_pass, ns)})",
            f"{n_mau(k_xa, ns)} ({pct(k_xa, ns)})",
            f"{n_mau(k_gan, ns)} ({pct(k_gan, ns)})",
        ])
    ket_rows.append([
        "Chung",
        str(n),
        f"{n_mau(n_pass, n)} ({pct(n_pass, n)})",
        f"{n_mau(n_xa, n)} ({pct(n_xa, n)})",
        f"{n_mau(n_gan, n)} ({pct(n_gan, n)})",
    ])
    tables["3.17"] = md_table(
        titles["3.17"],
        ["Tầng cỡ lúc chọn", "n tầng", "Đã ra, n/N (%)", "Chưa ra, còn đoạn xa, n/N (%)", "Chưa ra, chuyển đoạn gần, n/N (%)"],
        ket_rows,
        extra="Mẫu số N của mỗi hàng là số dòng trong tầng cỡ đó. Ba cột kết cục cộng đủ n tầng. Chỉ đếm mô tả.",
    )

    n_du_30 = int((df["khoang_theo_doi"] == 30).sum())
    n_truoc_30 = int((df["khoang_theo_doi"] < 30).sum())
    tables["3.18"] = md_table(
        titles["3.18"],
        ["Khoảng theo dõi", "n", "Tóm tắt, ngày", "Nhỏ nhất–lớn nhất, ngày", "n/N", "%"],
        [
            ["Toàn bộ: đến ngày sỏi ra hoặc ngày CT", str(n), f"{khoang['phuong_phap_chu']}: {khoang['tom_tat']}", khoang["min_max"], n_mau(n, n), pct(n, n)],
            ["Nhóm đã ra: đến ngày sỏi ra", str(n_pass), f"{khoang_pass['phuong_phap_chu']}: {khoang_pass['tom_tat']}", khoang_pass["min_max"], n_mau(n_pass, n), pct(n_pass, n)],
            ["Nhóm chưa ra: đến ngày CT sau 1 tháng", str(n_fail), "30,0 ở cả 12 dòng", "30,0–30,0", n_mau(n_fail, n), pct(n_fail, n)],
            ["Theo dõi đủ 30 ngày", str(n_du_30), "—", "—", n_mau(n_du_30, n), pct(n_du_30, n)],
            ["Kết thúc trước 30 ngày vì sỏi đã ra", str(n_truoc_30), "—", "—", n_mau(n_truoc_30, n), pct(n_truoc_30, n)],
        ],
        extra="Khoảng theo dõi suy ra từ ngày bắt đầu thuốc đến ngày sỏi ra nếu đã ra, hoặc đến ngày CT nếu chưa ra. Đây là biến dẫn xuất từ các cột ngày đã khóa, không thêm biến mới. Biểu đồ khoảng toàn mẫu lệch nên dùng trung vị.",
    )

    for key, fname, _title in TABLES:
        write_text(out_dir / fname, tables[key])

    save_hist(df["tuoi_nam"], "SIM — Tuổi năm tròn lúc chọn vào", "Tuổi (năm tròn)", out_dir / "hinh-3-1-tuoi.png")
    save_bar(["Nam", "Nữ"], [n_nam, n_nu], "SIM — Giới lúc chọn vào", out_dir / "hinh-3-2-gioi.png")
    save_hist(df["co_soi_luc_chon_mm"], "SIM — Cỡ sỏi lúc chọn trên CT không cản quang (mm)", "Cỡ sỏi (mm)", out_dir / "hinh-3-3-co-soi-luc-chon.png")
    save_bar(["Đã ra", "Chưa ra"], [n_pass, n_fail], "SIM — Sỏi đã ra trong 1 tháng", out_dir / "hinh-3-4-soi-da-ra.png")
    save_hist(passed["so_ngay_den_khi_soi_ra"], "SIM — Số ngày đến khi sỏi ra", "Số ngày", out_dir / "hinh-3-5-so-ngay-soi-ra.png")
    save_bar(["Giữ đoạn xa", "Chuyển đoạn gần"], [n_xa, n_gan], "SIM — Vị trí còn lại khi sỏi chưa ra", out_dir / "hinh-3-6-doi-doan.png")
    save_hist(unpassed["co_soi_sau_theo_doi_mm"], "SIM — Cỡ sỏi còn lại sau 1 tháng (mm)", "Cỡ sỏi (mm)", out_dir / "hinh-3-7-co-soi-sau.png")
    save_hist(unpassed["thay_doi_co_mm"], "SIM — Thay đổi cỡ sỏi khi chưa ra (mm)", "Thay đổi cỡ (mm)", out_dir / "hinh-3-8-doi-co.png")
    save_bar(["Có giảm đau", "Không giảm đau"], [n_pain, n - n_pain], "SIM — Dùng giảm đau khi đau", out_dir / "hinh-3-9-giam-dau.png")
    save_bar(
        ["Đến ngày 7", "Đến ngày 14", "Đến ngày 21", "Đến ngày 30"],
        [int((days_s <= d).sum()) for d in (7, 14, 21, 30)],
        "SIM — Số sỏi đã ra tích lũy theo mốc ngày",
        out_dir / "hinh-3-10-moc-tich-luy.png",
    )
    old_early = out_dir / "hinh-3-10-soi-ra-som.png"
    if old_early.exists():
        old_early.unlink()

    results = {
        "data_version": DATA_VERSION,
        "profile": "SIM",
        "nhan": "SIM / mô phỏng",
        "canh_bao": FOOTNOTE,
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
            "ket_cuc.so_ngay_den_khi_soi_ra": days,
            "theo_doi.khoang": khoang,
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
            "3.10": "hinh-3-10-moc-tich-luy.png",
        },
        "phan_bo_theo_bieu_do": SKEW,
    }
    write_text(out_dir / "results.json", json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    return results


def write_report(results: dict, out_dir: Path) -> Path:
    report = ROOT / "analysis" / "reports" / "C-T6-bang-ket-qua-sim.md"
    lines = [
        "# C-T6 — Bảng kết quả mô phỏng",
        "",
        FOOTNOTE,
        "",
        f"- Nguồn khóa: `{results['source']}`",
        f"- Seed: `{results['seed']}`; n_sim = 20 — không phải cỡ mẫu nghiên cứu",
        "- Không kiểm định so sánh. Không có p-value.",
        f"- Số bảng: {results['so_bang']}",
        "- Tiêu đề bảng không gắn chữ SIM; nhãn SIM nằm ở chú thích dưới mỗi bảng.",
        "",
        "## Danh mục bảng",
        "",
    ]
    for _key, fname, title in TABLES:
        lines.append(f"- {title} — `analysis/outputs/sim-v1.0/{fname}`")
    lines += ["", "## Nội dung bảng", ""]
    for _key, fname, title in TABLES:
        body = (out_dir / fname).read_text(encoding="utf-8")
        # Bỏ dòng tiêu đề trong file bảng để báo cáo không lặp “Bảng 3.x. Bảng 3.x”.
        body_lines = body.splitlines()
        if body_lines and body_lines[0].startswith("# "):
            body_lines = body_lines[1:]
        lines.append(f"## {title}")
        lines.append("")
        lines.extend(body_lines)
        lines.append("")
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
