#!/usr/bin/env python3
"""Phân tích mô tả bản SIM đang LOCK-SIM cho đề tài tamsulosin.

Chỉ đọc CSV đã LOCK-SIM và dictionary đã LOCK-VAR.
Bảng mô tả chính không kiểm định so sánh, không hồi quy, không Kaplan–Meier.
Có một bảng so sánh tỷ lệ đào thải theo nhóm lúc chọn trên dữ liệu SIM với giá trị p tham khảo.
KTC 95% chỉ cho một tỷ lệ (Wilson) hoặc một trung vị (khoảng nhị thức), không so sánh tầng.
Mọi số là mô phỏng — không phải kết quả nghiên cứu thật.

Ví dụ:
  python3 analysis/scripts/analyze_sim_tamsulosin.py
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from scipy.stats import chi2_contingency
from scipy.stats import fisher_exact
from scipy.stats import skew as scipy_skew

ROOT = Path(__file__).resolve().parents[2]
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from stats_mo_ta import (  # noqa: E402
    MEDIAN_CI_NAME,
    WILSON_NAME,
    median_ci_order,
    median_ci_text,
    n_mau,
    pct,
    vn_num,
    wilson_ci,
    wilson_ci_pct,
)

DEFAULT_DICT = ROOT / "data" / "dictionaries" / "bien-so-tamsulosin.yaml"
DEFAULT_STATE = ROOT / ".ai" / "state.yaml"


def load_sim_lock() -> dict:
    with DEFAULT_STATE.open(encoding="utf-8") as f:
        state = yaml.safe_load(f)
    sim = (state.get("locks") or {}).get("sim") or {}
    if not sim.get("version") or not sim.get("source"):
        raise SystemExit("LOCK-SIM thiếu version hoặc source")
    return sim


SIM_LOCK = load_sim_lock()
DATA_VERSION = str(SIM_LOCK["version"])
DEFAULT_CSV = ROOT / str(SIM_LOCK["source"])

TABLES = [
    ("3.1", "bang-3-1-tuoi-gioi.md", "Bảng 3.1. Tuổi và giới của người bệnh sỏi niệu quản đoạn xa lúc chọn vào nghiên cứu"),
    ("3.2", "bang-3-2-co-soi-luc-chon.md", "Bảng 3.2. Đường kính lớn nhất của sỏi niệu quản đoạn xa lúc chọn trên CT tiết niệu không cản quang"),
    ("3.3", "bang-3-3-tuoi-co-theo-gioi.md", "Bảng 3.3. Tuổi và đường kính lớn nhất lúc chọn theo giới"),
    ("3.4", "bang-3-4-tuoi-co-theo-nhom-tuoi.md", "Bảng 3.4. Tuổi và đường kính lớn nhất lúc chọn theo nhóm tuổi trình bày"),
    ("3.5", "bang-3-5-tuan-thu.md", "Bảng 3.5. Tuân thủ tiêu chuẩn chọn, tiêu chuẩn loại và cách dùng tamsulosin 0,4 mg"),
    ("3.6", "bang-3-6-giam-dau.md", "Bảng 3.6. Dùng thuốc giảm đau khi đau trong thời gian dùng tamsulosin"),
    ("3.7", "bang-3-7-soi-da-ra.md", "Bảng 3.7. Tỷ lệ sỏi niệu quản đoạn xa đã ra sau khi dùng tamsulosin"),
    ("3.8", "bang-3-8-soi-da-ra-theo-tuoi.md", "Bảng 3.8. Sỏi niệu quản đã ra theo nhóm tuổi trình bày"),
    ("3.9", "bang-3-9-soi-da-ra-theo-gioi.md", "Bảng 3.9. Sỏi niệu quản đã ra theo giới"),
    ("3.10", "bang-3-10-soi-da-ra-theo-co.md", "Bảng 3.10. Sỏi niệu quản đã ra theo tầng đường kính lớn nhất lúc chọn"),
    ("3.11", "bang-3-11-soi-da-ra-theo-giam-dau.md", "Bảng 3.11. Sỏi niệu quản đã ra theo dùng thuốc giảm đau khi đau"),
    ("3.12", "bang-3-12-co-soi-theo-ket-cuc.md", "Bảng 3.12. Đường kính lớn nhất lúc chọn ở nhóm sỏi đã ra và nhóm sỏi chưa ra"),
    ("3.13", "bang-3-13-so-ngay-soi-ra.md", "Bảng 3.13. Số ngày từ lúc bắt đầu dùng tamsulosin đến khi sỏi niệu quản ra"),
    ("3.14", "bang-3-14-moc-tich-luy.md", "Bảng 3.14. Số sỏi đã ra tích lũy theo mốc ngày 7, 14, 21 và 30"),
    ("3.15", "bang-3-15-soi-chua-ra-vi-tri.md", "Bảng 3.15. Vị trí sỏi còn lại trên CT sau 1 tháng ở người bệnh sỏi chưa ra"),
    ("3.16", "bang-3-16-co-soi-chua-ra.md", "Bảng 3.16. Đường kính lớn nhất và thay đổi đường kính ở người bệnh sỏi chưa ra"),
    ("3.17", "bang-3-17-ket-cuc-theo-co.md", "Bảng 3.17. Kết cục theo tầng đường kính lớn nhất lúc chọn"),
    ("3.18", "bang-3-18-khoang-theo-doi.md", "Bảng 3.18. Thời gian theo dõi từ lúc bắt đầu dùng tamsulosin đến khi sỏi ra hoặc đến ngày CT"),
    ("3.19", "bang-3-19-chieu-dai-rong-ct.md", "Bảng 3.19. Chiều dài và chiều rộng sỏi niệu quản đoạn xa trên CT tiết niệu không cản quang"),
]
LV_TABLES = [
    ("LV-1", "bang-lv-1-dac-diem-nguoi-benh.md", "Bảng LV-1. Đặc điểm người bệnh lúc chọn vào nghiên cứu"),
    ("LV-1B", "bang-lv-1b-dac-diem-soi.md", "Bảng LV-1b. Đặc điểm sỏi niệu quản đoạn xa lúc chọn vào nghiên cứu"),
    ("LV-2", "bang-lv-2-mo-ta-do-ct.md", "Bảng LV-2. Kích thước sỏi niệu quản đoạn xa trên cắt lớp vi tính"),
    ("LV-3", "bang-lv-3-tuan-thu-giam-dau.md", "Bảng LV-3. Dùng tamsulosin và giảm đau trong thời gian điều trị"),
    ("LV-4", "bang-lv-4-soi-da-ra.md", "Bảng LV-4. Tỷ lệ đào thải sỏi niệu quản đoạn xa"),
    ("LV-4B", "bang-lv-4b-so-sanh-ty-le-dao-thai.md", "Bảng LV-4b. So sánh tỷ lệ đào thải sỏi khi CT xác nhận theo nhóm lúc chọn"),
    ("LV-5", "bang-lv-5-so-ngay-va-moc.md", "Bảng LV-5. Thời gian đào thải sỏi niệu quản đoạn xa"),
    ("LV-6", "bang-lv-6-soi-chua-ra.md", "Bảng LV-6. Vị trí và kích thước sỏi còn lại khi chưa đào thải được"),
    ("LV-7", "bang-lv-7-khoang-theo-doi.md", "Bảng LV-7. Thời gian theo dõi đến ngày cắt lớp vi tính đánh giá kết quả"),
]

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_lock(csv_path: Path) -> dict:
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
    if sha256_file(DEFAULT_DICT) != var.get("sha256"):
        raise SystemExit("Checksum dictionary lệch LOCK-VAR")
    return state


def load_dictionary() -> dict:
    data = yaml.safe_load(DEFAULT_DICT.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "bien" not in data:
        raise SystemExit("Dictionary không đọc được")
    return data


def dict_index(dictionary: dict) -> dict[str, dict]:
    return {item["ten"]: item for item in dictionary.get("bien") or [] if "ten" in item}


def footnote(n: int) -> str:
    return (
        f"Chú thích: Số liệu SIM / mô phỏng từ bộ `{DATA_VERSION}`. "
        f"n = {n} không phải cỡ mẫu nghiên cứu. "
        "Các bảng mô tả chính không kiểm định so sánh. "
        f"KTC 95% một tỷ lệ: phương pháp {WILSON_NAME}. "
        f"KTC 95% một trung vị: {MEDIAN_CI_NAME}. "
        "KTC không dùng để so sánh tầng. "
        "Không dùng để kết luận."
    )


def dau_tru_trinh_bay(text: str) -> str:
    """Đổi dấu trừ ASCII đứng trước chữ số thành dấu trừ typographic trên bảng LV."""
    chars: list[str] = []
    for i, ch in enumerate(text):
        if ch == "-" and i + 1 < len(text) and text[i + 1].isdigit():
            prev = text[i - 1] if i else ""
            if prev == "" or prev in " ([:":
                chars.append("−")
                continue
        chars.append(ch)
    return "".join(chars)


def md_table(title: str, headers: list[str], rows: list[list[str]], extra: str | None, n: int) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows]
    parts = [title, "", line, sep, *body, ""]
    if extra:
        parts.extend([extra, ""])
    parts.extend([footnote(n), ""])
    return "\n".join(parts)


def p_text(p_val: float | None) -> str:
    if p_val is None or np.isnan(p_val):
        return "—"
    if p_val < 0.001:
        return "< 0,001"
    return vn_num(p_val, 3)


def compare_pass_rate(df: pd.DataFrame, col: str, low: str, high: str) -> tuple[int, int, int, int, str]:
    g_low = df[df[col] == low]
    g_high = df[df[col] == high]
    low_pass = int((g_low["soi_da_ra"] == 1).sum())
    low_fail = int((g_low["soi_da_ra"] == 0).sum())
    high_pass = int((g_high["soi_da_ra"] == 1).sum())
    high_fail = int((g_high["soi_da_ra"] == 0).sum())
    table = np.array([[low_pass, low_fail], [high_pass, high_fail]])
    if (table < 5).any():
        _odds, p_val = fisher_exact(table)
        test_name = "Fisher exact"
    else:
        _chi2, p_val, _dof, _exp = chi2_contingency(table, correction=False)
        test_name = "Chi-square Pearson"
    return low_pass, low_fail, high_pass, high_fail, f"{p_text(float(p_val))} ({test_name})"


def write_text(path: Path, text: str) -> None:
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def save_hist(series: pd.Series, title: str, xlabel: str, path: Path) -> None:
    s = pd.to_numeric(series, errors="coerce").dropna()
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    bins = min(8, max(4, int(np.sqrt(max(len(s), 1)) + 1)))
    ax.hist(s, bins=bins, color="#4C78A8", edgecolor="white")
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


def decide_skew(series: pd.Series) -> dict:
    """Quyết định lệch theo hình phân phối đã lưu.

    Quy tắc vận hành ghi lại được, đối chiếu hình đã lưu:
    - n ≤ 8: biểu đồ khó đọc đối xứng → trung vị
    - |hệ số lệch mẫu| ≥ 0,5 → trung vị
    - |trung bình − trung vị| / ĐLC ≥ 0,25 → trung vị
    - biểu đồ từ hai đỉnh trở lên → trung vị
    - còn lại: trung bình ± ĐLC
    """
    s = pd.to_numeric(series, errors="coerce").dropna()
    n = int(s.shape[0])
    if n == 0:
        return {"n": 0, "bieu_do_lech": True, "he_so_lech": None, "so_dinh": 0, "ly_do": "không có số"}
    mean = float(s.mean())
    median = float(s.median())
    sd = float(s.std(ddof=1)) if n > 1 else 0.0
    if n <= 2 or float(s.nunique()) <= 1 or sd == 0.0:
        g1 = None
    else:
        g1 = float(scipy_skew(s.to_numpy(), bias=False))
    bins = min(8, max(4, int(np.sqrt(max(n, 1)) + 1)))
    counts, _edges = np.histogram(s.to_numpy(), bins=bins)
    peaks = 0
    for i, c in enumerate(counts):
        left = counts[i - 1] if i > 0 else -1
        right = counts[i + 1] if i < len(counts) - 1 else -1
        # Đỉnh chặt: cao hơn hai bên, tránh đếm mặt bằng thành nhiều đỉnh.
        if c > 0 and c > left and c > right:
            peaks += 1
    reasons = []
    skewed = False
    if n <= 8:
        skewed = True
        reasons.append(f"n = {n} ≤ 8")
    if g1 is not None and abs(g1) >= 0.5:
        skewed = True
        reasons.append(f"|hệ số lệch| = {vn_num(abs(g1), 2)} ≥ 0,50")
    if sd > 0 and abs(mean - median) / sd >= 0.25:
        skewed = True
        reasons.append("|TB − trung vị| / ĐLC ≥ 0,25")
    if n > 8 and peaks >= 2:
        skewed = True
        reasons.append(f"biểu đồ có {peaks} đỉnh")
    if not reasons:
        reasons.append("biểu đồ không lệch theo quy tắc đã ghi")
    return {
        "n": n,
        "bieu_do_lech": skewed,
        "he_so_lech": None if g1 is None else round(g1, 4),
        "so_dinh": peaks,
        "ly_do": "; ".join(reasons),
    }


def summarize(series: pd.Series, key: str, decision: dict, min_max_digits: int = 1) -> dict:
    s = pd.to_numeric(series, errors="coerce").dropna()
    n = int(s.shape[0])
    skewed = bool(decision.get("bieu_do_lech"))
    if n == 0:
        return {"n": 0, "tom_tat": "—", "hien_thi": "—", "bieu_do_lech": skewed, "khoa": key}
    q1 = float(s.quantile(0.25))
    q3 = float(s.quantile(0.75))
    out = {
        "khoa": key,
        "n": n,
        "min": float(s.min()),
        "max": float(s.max()),
        "mean": float(s.mean()),
        "sd": float(s.std(ddof=1)) if n > 1 else 0.0,
        "median": float(s.median()),
        "q1": q1,
        "q3": q3,
        "bieu_do_lech": skewed,
        "ly_do_lech": decision.get("ly_do"),
        "he_so_lech": decision.get("he_so_lech"),
        "hinh_phan_bo": f"hinh-phan-bo-{key.replace('_', '-')}.png",
        "phuong_phap": "trung_vi" if skewed else "trung_binh_do_lech_chuan",
    }
    if skewed:
        out["tom_tat"] = f"{vn_num(out['median'])} ({vn_num(q1)}–{vn_num(q3)})"
        out["phuong_phap_chu"] = "Trung vị (khoảng tứ phân vị)"
        ci = median_ci_order(s)
        if ci:
            out["ktc_trung_vi"] = {
                "lo": ci[0],
                "hi": ci[1],
                "phuong_phap": MEDIAN_CI_NAME,
                "hien_thi": median_ci_text(s),
            }
    else:
        out["tom_tat"] = f"{vn_num(out['mean'])} ± {vn_num(out['sd'])}"
        out["phuong_phap_chu"] = "TB ± ĐLC"
    out["hien_thi"] = f"{out['phuong_phap_chu']}: {out['tom_tat']}"
    if min_max_digits == 0:
        out["min_max"] = f"{int(out['min'])}–{int(out['max'])}"
    else:
        out["min_max"] = f"{vn_num(out['min'], min_max_digits)}–{vn_num(out['max'], min_max_digits)}"
    return out


def ktc_median_cell(summary: dict, allow: bool) -> str:
    if not allow or not summary.get("bieu_do_lech"):
        return "—"
    info = summary.get("ktc_trung_vi") or {}
    return info.get("hien_thi") or "—"


def age_group(age: pd.Series) -> pd.Series:
    out = pd.Series(index=age.index, dtype="object")
    out[age <= 40] = "19–40"
    out[(age >= 41) & (age <= 60)] = "41–60"
    out[age >= 61] = "≥ 61"
    return out


def size_group(size: pd.Series) -> pd.Series:
    return pd.Series(np.where(size < 5, "< 5 mm", "5 đến < 10 mm"), index=size.index)


def bind_analysis_size(df: pd.DataFrame) -> pd.DataFrame:
    """Đường kính lớn nhất là biến phân tích chính. Cột cũ phải bằng giá trị đó."""
    out = df.copy()
    required = (
        "kich_thuoc_ct_luc_chon_nguyen_ban",
        "chieu_dai_soi_luc_chon_mm",
        "chieu_rong_soi_luc_chon_mm",
        "duong_kinh_lon_nhat_luc_chon_mm",
        "co_soi_luc_chon_mm",
    )
    for col in required:
        if col not in out.columns:
            raise SystemExit(f"CSV thiếu cột {col}")
    max0 = pd.to_numeric(out["duong_kinh_lon_nhat_luc_chon_mm"], errors="coerce")
    old0 = pd.to_numeric(out["co_soi_luc_chon_mm"], errors="coerce")
    if max0.isna().any():
        raise SystemExit("Đường kính lớn nhất lúc chọn thiếu — không bịa số")
    if not (max0 == old0).all():
        raise SystemExit("co_soi_luc_chon_mm lệch duong_kinh_lon_nhat_luc_chon_mm")
    out["co_soi_luc_chon_mm"] = max0
    if "duong_kinh_lon_nhat_sau_theo_doi_mm" in out.columns:
        max1 = pd.to_numeric(out["duong_kinh_lon_nhat_sau_theo_doi_mm"], errors="coerce")
        old1 = pd.to_numeric(out["co_soi_sau_theo_doi_mm"], errors="coerce")
        both = max1.notna() | old1.notna()
        if both.any() and not (max1.fillna(-1) == old1.fillna(-1)).all():
            raise SystemExit("co_soi_sau_theo_doi_mm lệch duong_kinh_lon_nhat_sau_theo_doi_mm")
        out["co_soi_sau_theo_doi_mm"] = max1
    return out


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    out = bind_analysis_size(df)
    out["ngay_bd"] = pd.to_datetime(out["ngay_bat_dau_tamsulosin"])
    out["ngay_bao"] = pd.to_datetime(out["ngay_bao_soi_ra"]) if "ngay_bao_soi_ra" in out.columns else pd.NaT
    out["ngay_ra"] = pd.to_datetime(out["ngay_soi_ra"])
    out["ngay_ct"] = pd.to_datetime(out["ngay_ct_sau_1_thang"])
    out["ngay_moc"] = out["ngay_ct"].fillna(out["ngay_ra"])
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


def collect_series(df: pd.DataFrame) -> dict[str, pd.Series]:
    passed = df[df["soi_da_ra"] == 1]
    unpassed = df[df["soi_da_ra"] == 0]
    xa = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_xa"]
    gan = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_gan"]
    nam = df[df["gioi"] == "nam"]
    nu = df[df["gioi"] == "nu"]
    out: dict[str, pd.Series] = {
        "tuoi": df["tuoi_nam"],
        "co0": df["co_soi_luc_chon_mm"],
        "tuoi_nam": nam["tuoi_nam"],
        "tuoi_nu": nu["tuoi_nam"],
        "co_nam": nam["co_soi_luc_chon_mm"],
        "co_nu": nu["co_soi_luc_chon_mm"],
        "days": passed["so_ngay_den_khi_soi_ra"],
        "days_lt5": passed.loc[passed["tang_co"] == "< 5 mm", "so_ngay_den_khi_soi_ra"],
        "days_ge5": passed.loc[passed["tang_co"] == "5 đến < 10 mm", "so_ngay_den_khi_soi_ra"],
        "co_lt5": df.loc[df["tang_co"] == "< 5 mm", "co_soi_luc_chon_mm"],
        "co_ge5": df.loc[df["tang_co"] == "5 đến < 10 mm", "co_soi_luc_chon_mm"],
        "co_pass": passed["co_soi_luc_chon_mm"],
        "co_fail": unpassed["co_soi_luc_chon_mm"],
        "co_sau": unpassed["co_soi_sau_theo_doi_mm"],
        "dco": unpassed["thay_doi_co_mm"],
        "co_sau_xa": xa["co_soi_sau_theo_doi_mm"],
        "co_sau_gan": gan["co_soi_sau_theo_doi_mm"],
        "dco_xa": xa["thay_doi_co_mm"],
        "dco_gan": gan["thay_doi_co_mm"],
        "co0_xa": xa["co_soi_luc_chon_mm"],
        "co0_gan": gan["co_soi_luc_chon_mm"],
        "khoang": df["khoang_theo_doi"],
        "khoang_pass": passed["khoang_theo_doi"],
        "khoang_fail": unpassed["khoang_theo_doi"],
        "dai0": df["chieu_dai_soi_luc_chon_mm"],
        "rong0": df["chieu_rong_soi_luc_chon_mm"],
        "dai1": unpassed["chieu_dai_soi_sau_theo_doi_mm"],
        "rong1": unpassed["chieu_rong_soi_sau_theo_doi_mm"],
        "cr0": df["creatinin_luc_chon_umol_l"],
        "cr1": df["creatinin_ngay_ct_ket_cuc_umol_l"],
        "voltaren": df["so_lan_dat_voltaren"],
    }
    for key, label in [("19–40", "19_40"), ("41–60", "41_60"), ("≥ 61", "ge61")]:
        sub = df[df["nhom_tuoi"] == key]
        out[f"tuoi_{label}"] = sub["tuoi_nam"]
        out[f"co_{label}"] = sub["co_soi_luc_chon_mm"]
    return out


def analyze(df: pd.DataFrame, out_dir: Path, dictionary: dict) -> dict:
    if not (df["nhan_du_lieu"] == "SIM").all():
        raise SystemExit("CSV có dòng không gắn nhãn SIM")
    idx = dict_index(dictionary)
    for col in (
        "tuoi_nam",
        "gioi",
        "duong_kinh_lon_nhat_luc_chon_mm",
        "chieu_dai_soi_luc_chon_mm",
        "chieu_rong_soi_luc_chon_mm",
        "co_soi_luc_chon_mm",
        "soi_da_ra",
        "dung_giam_dau_khi_dau",
        "ngay_bao_soi_ra",
        "ngay_ct_sau_1_thang",
        "ct_sau_1_thang_khong_con_soi_nq",
        "ben_soi",
        "creatinin_luc_chon_umol_l",
        "creatinin_ngay_ct_ket_cuc_umol_l",
        "so_lan_dat_voltaren",
        "chuyen_ngoai_khoa_dat_voltaren_lan_3",
        "ngay_dung_dem_giam_dau",
        "tc_loai_soi_hai_ben",
    ):
        if col not in df.columns:
            raise SystemExit(f"CSV thiếu cột {col}")
        if col not in idx:
            raise SystemExit(f"Dictionary thiếu biến {col}")
        thong_ke = str(idx[col].get("thong_ke") or "")
        if col in ("tuoi_nam", "duong_kinh_lon_nhat_luc_chon_mm", "co_soi_luc_chon_mm") and "trung bình" not in thong_ke.lower() and "trung vị" not in thong_ke.lower() and "phân tích chính" not in thong_ke.lower():
            raise SystemExit(f"Dictionary {col} không ghi thống kê định lượng đã khóa")

    df = prepare(df)
    passed_mask = df["soi_da_ra"] == 1
    ct_clear = pd.to_numeric(df["ct_sau_1_thang_khong_con_soi_nq"], errors="coerce")
    if (passed_mask & df["ngay_ct"].isna()).any():
        raise SystemExit("Dòng sỏi đã ra thiếu CT xác nhận — không bịa CT")
    if (passed_mask & (ct_clear != 1)).any():
        raise SystemExit("Dòng sỏi đã ra không có CT xác nhận không còn sỏi niệu quản")
    if (passed_mask & (df["ngay_ra"] != df["ngay_ct"])).any():
        raise SystemExit("Ngày sỏi đã ra phải bằng ngày CT xác nhận")
    days_num = pd.to_numeric(df["so_ngay_den_khi_soi_ra"], errors="coerce")
    expected_days = (df["ngay_ct"] - df["ngay_bd"]).dt.days
    if (passed_mask & (days_num != expected_days)).any():
        raise SystemExit("Số ngày đào thải sỏi phải lấy ngày CT xác nhận")
    report_no_ct = df["ngay_bao"].notna() & df["ngay_ct"].isna()
    if (report_no_ct & passed_mask).any():
        raise SystemExit("Báo ra nhưng không có CT thì không được ghi đã ra")
    if not df["ben_soi"].isin(["trai", "phai"]).all():
        raise SystemExit("Bên sỏi chỉ nhận trái hoặc phải")
    if (pd.to_numeric(df["tc_loai_soi_hai_ben"], errors="coerce") != 0).any():
        raise SystemExit("Mẫu phân tích không nhận sỏi hai bên")
    creat0 = pd.to_numeric(df["creatinin_luc_chon_umol_l"], errors="coerce")
    creat1 = pd.to_numeric(df["creatinin_ngay_ct_ket_cuc_umol_l"], errors="coerce")
    if creat0.isna().any() or creat1.isna().any() or (creat0 <= 0).any() or (creat1 <= 0).any():
        raise SystemExit("Creatinin thiếu hoặc không dương — không bịa số và không đặt ngưỡng")
    volt = pd.to_numeric(df["so_lan_dat_voltaren"], errors="coerce")
    switch = pd.to_numeric(df["chuyen_ngoai_khoa_dat_voltaren_lan_3"], errors="coerce")
    pain = pd.to_numeric(df["dung_giam_dau_khi_dau"], errors="coerce")
    if volt.isna().any() or (volt < 0).any() or ((volt % 1) != 0).any():
        raise SystemExit("Số lần đặt Voltaren phải là số nguyên không âm")
    if not switch.isin([0, 1]).all():
        raise SystemExit("Cờ chuyển ngoại khoa vì Voltaren lần 3 không hợp lệ")
    if ((pain == 1) != (volt > 0)).any():
        raise SystemExit("Dùng giảm đau khi đau phải khớp số lần đặt Voltaren")
    end_count = pd.to_datetime(df["ngay_dung_dem_giam_dau"], errors="coerce")
    if end_count.isna().any():
        raise SystemExit("Thiếu ngày kết thúc khoảng đếm Voltaren")
    if (switch == 0).any() and (end_count[switch == 0] != df.loc[switch == 0, "ngay_ct"]).any():
        raise SystemExit("Không chuyển ngoại khoa thì ngày hết đếm phải là ngày CT kết cục")
    inclusive_days = (end_count - df["ngay_bd"]).dt.days + 1
    if (inclusive_days < 1).any():
        raise SystemExit("Khoảng đếm Voltaren không hợp lệ")
    if (volt > 2 * inclusive_days).any():
        raise SystemExit("Số lần đặt Voltaren vượt tối đa 2 lần mỗi ngày")
    n = int(len(df))
    passed = df[df["soi_da_ra"] == 1]
    unpassed = df[df["soi_da_ra"] == 0]
    n_pass = int(len(passed))
    n_fail = int(len(unpassed))
    xa = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_xa"]
    gan = unpassed[unpassed["vi_tri_soi_con_lai"] == "doan_gan"]

    out_dir.mkdir(parents=True, exist_ok=True)
    for old in list(out_dir.glob("bang-*.md")) + list(out_dir.glob("hinh-*.png")):
        old.unlink()

    series_map = collect_series(df)
    decisions = {}
    summaries = {}
    phan_bo_files = {}
    xlabel = {
        "tuoi": "Tuổi (năm tròn)",
        "co0": "Đường kính lớn nhất (mm)",
        "days": "Số ngày",
        "khoang": "Số ngày",
        "dai0": "Chiều dài (mm)",
        "rong0": "Chiều rộng (mm)",
        "dai1": "Chiều dài (mm)",
        "rong1": "Chiều rộng (mm)",
        "cr0": "Creatinin (µmol/L)",
        "cr1": "Creatinin (µmol/L)",
        "voltaren": "Số lần đặt",
    }
    for key, series in series_map.items():
        fig_name = f"hinh-phan-bo-{key.replace('_', '-')}.png"
        save_hist(
            series,
            f"SIM — Phân phối {key}",
            xlabel.get(key, key),
            out_dir / fig_name,
        )
        decisions[key] = decide_skew(series)
        decisions[key]["hinh"] = fig_name
        summaries[key] = summarize(
            series,
            key,
            decisions[key],
            min_max_digits=0 if key.startswith("tuoi") or key in {"cr0", "cr1", "voltaren"} else 1,
        )
        phan_bo_files[key] = fig_name

    tuoi = summaries["tuoi"]
    co0 = summaries["co0"]
    days = summaries["days"]
    days_lt5 = summaries["days_lt5"]
    days_ge5 = summaries["days_ge5"]
    khoang = summaries["khoang"]
    khoang_pass = summaries["khoang_pass"]

    n_nam = int((df["gioi"] == "nam").sum())
    n_nu = int((df["gioi"] == "nu").sum())
    n_lt5 = int((df["tang_co"] == "< 5 mm").sum())
    n_ge5 = int((df["tang_co"] == "5 đến < 10 mm").sum())
    n_pain = int((df["dung_giam_dau_khi_dau"] == 1).sum())
    n_trai = int((df["ben_soi"] == "trai").sum())
    n_phai = int((df["ben_soi"] == "phai").sum())
    n_switch = int((df["chuyen_ngoai_khoa_dat_voltaren_lan_3"] == 1).sum())
    cr0 = summaries["cr0"]
    cr1 = summaries["cr1"]
    voltaren = summaries["voltaren"]
    n_xa = int(len(xa))
    n_gan = int(len(gan))
    n_ct_fail = int(unpassed["ngay_ct"].notna().sum())
    n_ct_pass = int(passed["ngay_ct"].notna().sum())
    n_early = int((df["soi_ra_truoc_het_1_thang"] == 1).sum())
    n_stop = int((df["da_dung_tamsulosin_khi_soi_ra"] == 1).sum())

    titles = {k: t for k, _, t in TABLES}
    files = {k: f for k, f, _ in TABLES}

    age_rows = []
    for key, label in [("19–40", "19–40 năm"), ("41–60", "41–60 năm"), ("≥ 61", "≥ 61 năm")]:
        sub = df[df["nhom_tuoi"] == key]
        age_rows.append([label, str(len(sub)), n_mau(len(sub), n), pct(len(sub), n)])

    tables = {}
    tables["3.1"] = md_table(
        titles["3.1"],
        ["Đặc điểm", "n", "n/N", "%", "Tóm tắt", "KTC 95%"],
        [
            [
                "Tuổi, năm tròn",
                str(tuoi["n"]),
                n_mau(tuoi["n"], n),
                "—",
                tuoi["hien_thi"],
                ktc_median_cell(tuoi, True),
            ],
            ["Tuổi nhỏ nhất–lớn nhất", str(tuoi["n"]), n_mau(tuoi["n"], n), "—", tuoi["min_max"], "—"],
            *[[f"Nhóm {r[0]}", r[1], r[2], r[3], "—", "—"] for r in age_rows],
            ["Giới nam", str(n_nam), n_mau(n_nam, n), pct(n_nam, n), "—", wilson_ci_pct(n_nam, n)],
            ["Giới nữ", str(n_nu), n_mau(n_nu, n), pct(n_nu, n), "—", wilson_ci_pct(n_nu, n)],
        ],
        extra=(
            f"Mẫu số N = {n}. Nhóm tuổi 19–40 / 41–60 / ≥ 61 chỉ là cách trình bày, không phải biến khóa mới trong dictionary. "
            "KTC 95% Wilson gắn tỷ lệ giới trên toàn mẫu. Không gắn KTC cho nhóm tuổi trình bày, không so sánh tầng. "
            f"Tuổi toàn mẫu: {tuoi['ly_do_lech']}. Hình: `{tuoi['hinh_phan_bo']}`."
        ),
        n=n,
    )

    size_lt5 = df[df["tang_co"] == "< 5 mm"]
    size_ge5 = df[df["tang_co"] == "5 đến < 10 mm"]
    co_lt5 = summaries["co_lt5"]
    co_ge5 = summaries["co_ge5"]
    n_ct0 = int((df["ct_khong_can_quang_luc_chon"] == 1).sum())
    tables["3.2"] = md_table(
        titles["3.2"],
        ["Chỉ số", "n", "n/N", "%", "Tóm tắt cỡ, mm", "KTC 95%"],
        [
            ["Đường kính lớn nhất lúc chọn, toàn mẫu", str(n), n_mau(n, n), pct(n, n), co0["hien_thi"], ktc_median_cell(co0, True)],
            ["Nhỏ nhất–lớn nhất", str(n), n_mau(n, n), "—", co0["min_max"], "—"],
            [
                "Cỡ dưới 5 mm, toàn mẫu",
                str(n_lt5),
                n_mau(n_lt5, n),
                pct(n_lt5, n),
                "—",
                wilson_ci_pct(n_lt5, n),
            ],
            ["Đo trên CT tiết niệu không cản quang", str(n_ct0), n_mau(n_ct0, n), pct(n_ct0, n), "—", "—"],
            ["Tầng dưới 5 mm", str(n_lt5), n_mau(n_lt5, n), pct(n_lt5, n), co_lt5["hien_thi"], "—"],
            ["Tầng từ 5 mm đến dưới 10 mm", str(n_ge5), n_mau(n_ge5, n), pct(n_ge5, n), co_ge5["hien_thi"], "—"],
        ],
        extra=(
            f"Mẫu số N = {n}. Ngưỡng cỡ dưới 5 mm chỉ là cách trình bày, không phải biến khóa mới. "
            f"Phân tích dùng đường kính lớn nhất. Cách tóm tắt toàn mẫu: {co0['hien_thi']}. "
            f"Lý do theo hình `{co0['hinh_phan_bo']}`: {co0['ly_do_lech']}. "
            "Giữ trung vị khi biểu đồ lệch hoặc có từ hai đỉnh. "
            "KTC 95% chỉ gắn hàng toàn mẫu khi dùng trung vị hoặc tỷ lệ một ước lượng, không so sánh tầng."
        ),
        n=n,
    )

    sex_rows = []
    for gioi, label, tuoi_key, co_key in [
        ("nam", "Nam", "tuoi_nam", "co_nam"),
        ("nu", "Nữ", "tuoi_nu", "co_nu"),
    ]:
        sub = df[df["gioi"] == gioi]
        ns = int(len(sub))
        tsum = summaries[tuoi_key]
        csum = summaries[co_key]
        k_lt5 = int((sub["tang_co"] == "< 5 mm").sum())
        sex_rows.append([
            label,
            str(ns),
            tsum["hien_thi"],
            csum["hien_thi"],
            f"{n_mau(k_lt5, ns)} ({pct(k_lt5, ns)})",
            f"{n_mau(ns - k_lt5, ns)} ({pct(ns - k_lt5, ns)})",
        ])
    tables["3.3"] = md_table(
        titles["3.3"],
        ["Giới", "n", "Tuổi, năm tròn", "Đường kính lớn nhất lúc chọn, mm", "Cỡ < 5 mm, n/N (%)", "Cỡ 5 đến < 10 mm, n/N (%)"],
        sex_rows + [[
            "Chung",
            str(n),
            tuoi["hien_thi"],
            co0["hien_thi"],
            f"{n_mau(n_lt5, n)} ({pct(n_lt5, n)})",
            f"{n_mau(n_ge5, n)} ({pct(n_ge5, n)})",
        ]],
        extra="Chỉ đếm mô tả theo giới. Mẫu số của mỗi hàng là số dòng trong giới đó. Không so sánh giữa nam và nữ. Không gắn KTC so sánh tầng.",
        n=n,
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
        tsum = summaries[tuoi_key]
        csum = summaries[co_key]
        k_lt5 = int((sub["tang_co"] == "< 5 mm").sum())
        age_detail.append([
            label,
            str(ns),
            f"{n_mau(nam, ns)} ({pct(nam, ns)})",
            f"{n_mau(ns - nam, ns)} ({pct(ns - nam, ns)})",
            tsum["hien_thi"],
            csum["hien_thi"],
            f"{n_mau(k_lt5, ns)} ({pct(k_lt5, ns)})",
        ])
    tables["3.4"] = md_table(
        titles["3.4"],
        ["Nhóm tuổi", "n", "Nam, n/N (%)", "Nữ, n/N (%)", "Tuổi", "Đường kính lớn nhất lúc chọn, mm", "Cỡ < 5 mm, n/N (%)"],
        age_detail,
        extra="Mẫu số của mỗi hàng là số dòng trong nhóm tuổi đó. Nhóm tuổi chỉ là cách trình bày. Không so sánh giữa các nhóm tuổi.",
        n=n,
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
            flag_row("Dùng thuốc hỗ trợ đào thải sỏi khác", df["dung_thuoc_ho_tro_dao_thai_soi_khac"], 1),
        ],
        extra=f"Đây là bảng kiểm tra tuân thủ lúc chọn và trong điều trị, không phải kết cục. Mẫu số N = {n}.",
        n=n,
    )

    pain_rows = [
        ["Có dùng giảm đau khi đau", str(n_pain), n_mau(n_pain, n), pct(n_pain, n), f"N = {n}"],
        ["Không dùng giảm đau", str(n - n_pain), n_mau(n - n_pain, n), pct(n - n_pain, n), f"N = {n}"],
    ]
    for gioi, label in [("nam", "Nam có dùng giảm đau"), ("nu", "Nữ có dùng giảm đau")]:
        sub = df[df["gioi"] == gioi]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        ns = int(len(sub))
        pain_rows.append([label, str(k), n_mau(k, ns), pct(k, ns), f"n tầng = {ns}"])
    for key, label in [("19–40", "Nhóm 19–40 năm có dùng giảm đau"), ("41–60", "Nhóm 41–60 năm có dùng giảm đau"), ("≥ 61", "Nhóm ≥ 61 năm có dùng giảm đau")]:
        sub = df[df["nhom_tuoi"] == key]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        ns = int(len(sub))
        pain_rows.append([label, str(k), n_mau(k, ns), pct(k, ns), f"n tầng = {ns}"])
    for key, label in [("< 5 mm", "Cỡ dưới 5 mm có dùng giảm đau"), ("5 đến < 10 mm", "Cỡ từ 5 mm đến dưới 10 mm có dùng giảm đau")]:
        sub = df[df["tang_co"] == key]
        k = int((sub["dung_giam_dau_khi_dau"] == 1).sum())
        ns = int(len(sub))
        pain_rows.append([label, str(k), n_mau(k, ns), pct(k, ns), f"n tầng = {ns}"])
    tables["3.6"] = md_table(
        titles["3.6"],
        ["Dùng giảm đau khi đau", "n", "n/N", "%", "Mẫu số"],
        pain_rows,
        extra="Hàng toàn mẫu dùng mẫu số toàn bộ. Hàng tầng dùng mẫu số tầng. Không so sánh giữa các tầng.",
        n=n,
    )

    def outcome_row(label: str, k: int, denom: int, mau_so: str, with_ci: bool) -> list[str]:
        ci = wilson_ci_pct(k, denom) if with_ci else "—"
        return [label, str(k), n_mau(k, denom), pct(k, denom), mau_so, ci]

    n_early_pass = int((passed["soi_ra_truoc_het_1_thang"] == 1).sum())
    n_ct_remain = int((pd.to_numeric(unpassed["ct_sau_1_thang_khong_con_soi_nq"], errors="coerce") == 0).sum())
    n_report_ct_remain = int(((df["soi_ra_truoc_het_1_thang"] == 1) & (df["soi_da_ra"] == 0)).sum())
    n_no_report = int((df["soi_ra_truoc_het_1_thang"] == 0).sum())
    n_report_no_ct = int((df["ngay_bao"].notna() & df["ngay_ct"].isna()).sum())
    tables["3.7"] = md_table(
        titles["3.7"],
        ["Kết cục trong 1 tháng", "n", "n/N", "%", "Mẫu số", "KTC 95% tỷ lệ"],
        [
            outcome_row("Sỏi đã ra khi CT không còn sỏi niệu quản", n_pass, n, f"N = {n}", True),
            outcome_row("Sỏi chưa ra", n_fail, n, f"N = {n}", False),
            outcome_row("Người bệnh báo sỏi ra trước hết 1 tháng", n_early, n, f"N = {n}", False),
            outcome_row("Đã dừng tamsulosin khi báo ra sớm", n_stop, n, f"N = {n}", False),
            outcome_row("Trong nhóm đã ra: CT xác nhận không còn sỏi", n_ct_pass, n_pass, f"n đã ra = {n_pass}", False),
            outcome_row("Trong nhóm đã ra: CT ngay khi báo", n_early_pass, n_pass, f"n đã ra = {n_pass}", False),
            outcome_row("Báo ra nhưng CT còn sỏi, không ghi đã ra", n_report_ct_remain, n, f"N = {n}", False),
            outcome_row("Báo ra nhưng không có CT, không ghi đã ra", n_report_no_ct, n, f"N = {n}", False),
            outcome_row("Chưa báo ra: CT ở mốc 1 tháng", n_no_report, n, f"N = {n}", False),
            outcome_row("Trong nhóm chưa ra: CT còn sỏi niệu quản", n_ct_remain, n_fail, f"n chưa ra = {n_fail}", False),
        ],
        extra=(
            f"Hàng toàn mẫu dùng mẫu số N = {n}. Hàng trong nhóm dùng mẫu số nhóm. "
            f"KTC 95% Wilson chỉ gắn cho tỷ lệ sỏi đã ra trên toàn bộ {n} dòng, không dùng để so sánh. "
            "Chỉ công nhận sỏi đã ra khi CT tiết niệu không cản quang không còn sỏi niệu quản. "
            "Người báo ra trước 1 tháng: CT ngay khi báo. Người chưa báo ra: CT ở mốc 1 tháng. "
            "Ngày báo chỉ để dừng thuốc, không thay CT. Báo ra nhưng không có CT: không ghi đã ra; không bịa CT."
        ),
        n=n,
    )

    outcome_headers = ["Tầng", "n tầng", "Sỏi đã ra, n/N", "Sỏi đã ra, %", "Sỏi chưa ra, n/N", "Sỏi chưa ra, %"]
    tables["3.8"] = md_table(
        titles["3.8"],
        outcome_headers,
        stratum_outcome_rows(df, "nhom_tuoi", [("19–40", "19–40 năm"), ("41–60", "41–60 năm"), ("≥ 61", "≥ 61 năm")]),
        extra="Mẫu số của mỗi hàng là số dòng trong nhóm tuổi đó. Chỉ đếm mô tả, không so sánh giữa các nhóm tuổi. Không gắn KTC so sánh tầng.",
        n=n,
    )
    tables["3.9"] = md_table(
        titles["3.9"],
        outcome_headers,
        stratum_outcome_rows(df, "gioi", [("nam", "Nam"), ("nu", "Nữ")]),
        extra="Mẫu số của mỗi hàng là số dòng trong giới đó. Chỉ đếm mô tả, không so sánh giữa nam và nữ. Không gắn KTC so sánh tầng.",
        n=n,
    )
    tables["3.10"] = md_table(
        titles["3.10"],
        outcome_headers,
        stratum_outcome_rows(df, "tang_co", [("< 5 mm", "Dưới 5 mm"), ("5 đến < 10 mm", "Từ 5 mm đến dưới 10 mm")]),
        extra="Mẫu số của mỗi hàng là số dòng trong tầng cỡ đó. Chỉ đếm mô tả, không so sánh giữa hai tầng cỡ. Không gắn KTC so sánh tầng.",
        n=n,
    )
    df = df.copy()
    df["tang_giam_dau"] = np.where(df["dung_giam_dau_khi_dau"] == 1, "Có giảm đau", "Không giảm đau")
    tables["3.11"] = md_table(
        titles["3.11"],
        outcome_headers,
        stratum_outcome_rows(df, "tang_giam_dau", [("Có giảm đau", "Có dùng giảm đau khi đau"), ("Không giảm đau", "Không dùng giảm đau")]),
        extra="Mẫu số của mỗi hàng là số dòng trong tầng dùng giảm đau. Chỉ đếm mô tả, không so sánh giữa hai tầng. Không gắn KTC so sánh tầng.",
        n=n,
    )

    co_pass = summaries["co_pass"]
    co_fail = summaries["co_fail"]

    def size_outcome_row(label: str, sub: pd.DataFrame, summary: dict) -> list[str]:
        ns = int(len(sub))
        k = int((sub["tang_co"] == "< 5 mm").sum())
        return [
            label,
            str(ns),
            summary["hien_thi"],
            summary["min_max"],
            f"{n_mau(k, ns)} ({pct(k, ns)})",
            f"{n_mau(ns - k, ns)} ({pct(ns - k, ns)})",
        ]

    tables["3.12"] = md_table(
        titles["3.12"],
        ["Nhóm kết cục", "n", "Đường kính lớn nhất lúc chọn, mm", "Nhỏ nhất–lớn nhất, mm", "Cỡ < 5 mm, n/N (%)", "Cỡ 5 đến < 10 mm, n/N (%)"],
        [
            size_outcome_row("Sỏi đã ra", passed, co_pass),
            size_outcome_row("Sỏi chưa ra", unpassed, co_fail),
            size_outcome_row("Chung", df, co0),
        ],
        extra="Mẫu số của mỗi hàng là số dòng trong nhóm kết cục đó. Chỉ mô tả cỡ lúc chọn theo nhóm, không so sánh. Không gắn KTC so sánh tầng.",
        n=n,
    )

    tables["3.13"] = md_table(
        titles["3.13"],
        ["Nhóm sỏi đã ra", "n", "Số ngày đến khi sỏi ra", "KTC 95% trung vị", "Nhỏ nhất–lớn nhất, ngày"],
        [
            ["Chung", str(days["n"]), days["hien_thi"], ktc_median_cell(days, True), days["min_max"]],
            ["Cỡ lúc chọn dưới 5 mm", str(days_lt5["n"]), days_lt5["hien_thi"], "—", str(days_lt5.get("min_max") or "—")],
            ["Cỡ lúc chọn từ 5 mm đến dưới 10 mm", str(days_ge5["n"]), days_ge5["hien_thi"], "—", str(days_ge5.get("min_max") or "—")],
        ],
        extra=(
            f"Chỉ tính trên dòng sỏi đã ra. Mẫu số là số dòng đã ra trong từng nhóm. "
            f"Số ngày lấy từ ngày bắt đầu thuốc đến ngày CT xác nhận sỏi đã ra, không lấy ngày báo. "
            f"KTC 95% trung vị ({MEDIAN_CI_NAME}) chỉ gắn hàng chung, không so sánh tầng. "
            f"Số ngày chung: {days['ly_do_lech']}."
        ),
        n=n,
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
        ["Mốc", "Số sỏi đã ra tích lũy", "n/N toàn bộ", "% tích lũy trên toàn bộ", "n/N trong số đã ra", "% trong số đã ra", "Số mới ra trong khoảng"],
        cum_rows,
        extra=(
            f"Mẫu số toàn bộ N = {n}. Mẫu số trong số đã ra là {n_pass}. "
            "Số mới ra là hiệu giữa hai mốc liên tiếp; mốc ngày 7 lấy từ ngày 0. "
            "Mốc ngày tính theo ngày CT xác nhận sỏi đã ra, không theo ngày báo. "
            "Đây là đếm tích lũy, không phải Kaplan–Meier."
        ),
        n=n,
    )

    tables["3.15"] = md_table(
        titles["3.15"],
        ["Vị trí còn lại và thay đổi đoạn", "n", "n/N chưa ra", "% trong nhóm chưa ra", "n/N toàn bộ", "% trên toàn bộ"],
        [
            ["Còn đoạn xa, giữ đoạn xa", str(n_xa), n_mau(n_xa, n_fail), pct(n_xa, n_fail), n_mau(n_xa, n), pct(n_xa, n)],
            ["Chuyển sang đoạn gần", str(n_gan), n_mau(n_gan, n_fail), pct(n_gan, n_fail), n_mau(n_gan, n), pct(n_gan, n)],
            ["Tổng sỏi chưa ra", str(n_fail), n_mau(n_fail, n_fail), pct(n_fail, n_fail), n_mau(n_fail, n), pct(n_fail, n)],
            ["Sỏi đã ra, không áp dụng vị trí còn lại", str(n_pass), "—", "—", n_mau(n_pass, n), pct(n_pass, n)],
        ],
        extra=(
            f"Lúc chọn, mọi dòng đều là sỏi đoạn xa. Vì vậy vị trí còn lại đoạn xa trùng với giữ đoạn xa, "
            f"và đoạn gần trùng với chuyển đoạn gần. Hai biến được gộp một bảng. Mẫu số nhóm chưa ra là {n_fail}."
        ),
        n=n,
    )

    def remain_row(label: str, sub: pd.DataFrame, key_base: str, key_sau: str, key_d: str) -> list[str]:
        ns = int(len(sub))
        base = summaries[key_base]
        sau = summaries[key_sau]
        dlt = summaries[key_d]
        giam = int((sub["thay_doi_co_mm"] < 0).sum())
        tang = int((sub["thay_doi_co_mm"] > 0).sum())
        giu = int((sub["thay_doi_co_mm"] == 0).sum())
        return [
            label,
            str(ns),
            base["hien_thi"],
            sau["hien_thi"],
            dlt["hien_thi"],
            f"{n_mau(giam, ns)} ({pct(giam, ns)})",
            f"{n_mau(giu, ns)} ({pct(giu, ns)})",
            f"{n_mau(tang, ns)} ({pct(tang, ns)})",
        ]

    tables["3.16"] = md_table(
        titles["3.16"],
        ["Nhóm chưa ra", "n", "Đường kính lớn nhất lúc chọn, mm", "Đường kính lớn nhất sau theo dõi, mm", "Thay đổi đường kính lớn nhất, mm", "Cỡ giảm, n/N (%)", "Không đổi, n/N (%)", "Cỡ tăng, n/N (%)"],
        [
            remain_row("Chung nhóm chưa ra", unpassed, "co_fail", "co_sau", "dco"),
            remain_row("Còn đoạn xa", xa, "co0_xa", "co_sau_xa", "dco_xa"),
            remain_row("Còn đoạn gần", gan, "co0_gan", "co_sau_gan", "dco_gan"),
        ],
        extra="Mẫu số của mỗi hàng là số dòng trong nhóm vị trí đó. Phân tích dùng đường kính lớn nhất trên CT tiết niệu không cản quang. Không so sánh giữa các hàng.",
        n=n,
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
        extra="Mẫu số của mỗi hàng là số dòng trong tầng cỡ đó. Ba cột kết cục cộng đủ n tầng. Chỉ đếm mô tả.",
        n=n,
    )

    n_du_30 = int((df["khoang_theo_doi"] == 30).sum())
    n_truoc_30 = int((df["khoang_theo_doi"] < 30).sum())
    fail_days = unpassed["khoang_theo_doi"]
    fail_unique = sorted({int(x) for x in fail_days.tolist()})
    if len(fail_unique) == 1:
        fail_tom_tat = f"{vn_num(fail_unique[0])} ở cả {n_fail} dòng"
        fail_minmax = f"{vn_num(fail_unique[0])}–{vn_num(fail_unique[0])}"
    else:
        fail_sum = summaries["khoang_fail"]
        fail_tom_tat = fail_sum["hien_thi"]
        fail_minmax = fail_sum["min_max"]
    tables["3.18"] = md_table(
        titles["3.18"],
        ["Khoảng theo dõi", "n", "Tóm tắt, ngày", "KTC 95% trung vị", "Nhỏ nhất–lớn nhất, ngày", "n/N", "%"],
        [
            ["Toàn bộ: đến ngày CT kết cục", str(n), khoang["hien_thi"], ktc_median_cell(khoang, True), khoang["min_max"], n_mau(n, n), pct(n, n)],
            ["Nhóm đã ra: đến ngày CT xác nhận", str(n_pass), khoang_pass["hien_thi"], "—", khoang_pass["min_max"], n_mau(n_pass, n), pct(n_pass, n)],
            ["Nhóm chưa ra: đến ngày CT kết cục", str(n_fail), fail_tom_tat, "—", fail_minmax, n_mau(n_fail, n), pct(n_fail, n)],
            ["CT kết cục ở ngày 30", str(n_du_30), "—", "—", "—", n_mau(n_du_30, n), pct(n_du_30, n)],
            ["CT kết cục trước ngày 30 vì báo ra sớm", str(n_truoc_30), "—", "—", "—", n_mau(n_truoc_30, n), pct(n_truoc_30, n)],
        ],
        extra=(
            "Khoảng theo dõi suy ra từ ngày bắt đầu thuốc đến ngày CT kết cục. "
            "Ngày báo không dùng làm mốc theo dõi. Đây là biến dẫn xuất từ các cột ngày đã khóa. "
            f"KTC 95% trung vị chỉ gắn hàng toàn bộ khi dùng trung vị. {khoang['ly_do_lech']}."
        ),
        n=n,
    )

    dai0 = summaries["dai0"]
    rong0 = summaries["rong0"]
    dai1 = summaries["dai1"]
    rong1 = summaries["rong1"]
    n_axb0 = int(df["kich_thuoc_ct_luc_chon_nguyen_ban"].astype(str).str.contains("×").sum())
    n_hai_chieu0 = int(
        (
            pd.to_numeric(df["chieu_dai_soi_luc_chon_mm"], errors="coerce").notna()
            & pd.to_numeric(df["chieu_rong_soi_luc_chon_mm"], errors="coerce").notna()
        ).sum()
    )
    n_hai_chieu1 = int(
        (
            pd.to_numeric(unpassed["chieu_dai_soi_sau_theo_doi_mm"], errors="coerce").notna()
            & pd.to_numeric(unpassed["chieu_rong_soi_sau_theo_doi_mm"], errors="coerce").notna()
        ).sum()
    )
    n_axb1 = int(unpassed["kich_thuoc_ct_sau_theo_doi_nguyen_ban"].astype(str).str.contains("×").sum())
    tables["3.19"] = md_table(
        titles["3.19"],
        ["Chỉ số", "n", "n/N", "%", "Tóm tắt, mm", "KTC 95%"],
        [
            ["CT nguyên bản dạng A × B lúc chọn", str(n_axb0), n_mau(n_axb0, n), pct(n_axb0, n), "—", "—"],
            ["Đủ chiều dài và chiều rộng lúc chọn", str(n_hai_chieu0), n_mau(n_hai_chieu0, n), pct(n_hai_chieu0, n), "—", "—"],
            ["Chiều dài lúc chọn, toàn mẫu", str(dai0["n"]), n_mau(dai0["n"], n), "—", dai0["hien_thi"], ktc_median_cell(dai0, True)],
            ["Chiều dài lúc chọn, nhỏ nhất–lớn nhất", str(dai0["n"]), n_mau(dai0["n"], n), "—", dai0["min_max"], "—"],
            ["Chiều rộng lúc chọn, toàn mẫu", str(rong0["n"]), n_mau(rong0["n"], n), "—", rong0["hien_thi"], ktc_median_cell(rong0, True)],
            ["Chiều rộng lúc chọn, nhỏ nhất–lớn nhất", str(rong0["n"]), n_mau(rong0["n"], n), "—", rong0["min_max"], "—"],
            ["Đường kính lớn nhất lúc chọn, tham chiếu", str(co0["n"]), n_mau(co0["n"], n), "—", co0["hien_thi"], "—"],
            ["Đủ chiều dài và chiều rộng khi chưa ra", str(n_hai_chieu1), n_mau(n_hai_chieu1, n_fail), pct(n_hai_chieu1, n_fail), "—", "—"],
            ["CT nguyên bản dạng A × B khi chưa ra", str(n_axb1), n_mau(n_axb1, n_fail), pct(n_axb1, n_fail), "—", "—"],
            ["Chiều dài sau theo dõi, nhóm chưa ra", str(dai1["n"]), n_mau(dai1["n"], n_fail), "—", dai1["hien_thi"], "—"],
            ["Chiều rộng sau theo dõi, nhóm chưa ra", str(rong1["n"]), n_mau(rong1["n"], n_fail), "—", rong1["hien_thi"], "—"],
        ],
        extra=(
            f"Mẫu số lúc chọn N = {n}. Mẫu số sau theo dõi là nhóm chưa ra n = {n_fail}. "
            "Bảng này chỉ mô tả đo CT: mô tả nguyên bản, chiều dài, chiều rộng. "
            "Nếu ghi A × B thì dài = số lớn, rộng = số nhỏ, đường kính lớn nhất = số lớn. Không lấy trung bình. "
            "Phân tích kết quả vẫn dùng đường kính lớn nhất, xem Bảng 3.2 và Bảng 3.16. "
            f"Chiều dài lúc chọn: {dai0['ly_do_lech']}. Hình: `{dai0['hinh_phan_bo']}`. "
            f"Chiều rộng lúc chọn: {rong0['ly_do_lech']}. Hình: `{rong0['hinh_phan_bo']}`. "
            "KTC 95% chỉ gắn hàng toàn mẫu lúc chọn khi dùng trung vị, không so sánh tầng. "
            "Hình phân phối giữ trong bundle, không đưa vào danh mục biểu đồ luận văn."
        ),
        n=n,
    )

    lv_titles = {k: t for k, _, t in LV_TABLES}
    lv_titles["LV-1"] = f"{lv_titles['LV-1']} (n = {n})"
    lv_titles["LV-1B"] = f"{lv_titles['LV-1B']} (n = {n})"
    lv_titles["LV-2"] = f"{lv_titles['LV-2']} (n = {n})"
    lv_titles["LV-3"] = f"{lv_titles['LV-3']} (n = {n})"
    lv_titles["LV-4"] = f"{lv_titles['LV-4']} (n = {n})"
    lv_titles["LV-4B"] = f"{lv_titles['LV-4B']} (n = {n})"
    lv_titles["LV-5"] = f"{lv_titles['LV-5']} (n = {n})"
    lv_titles["LV-6"] = f"{lv_titles['LV-6']} (n = {n_fail})"
    lv_titles["LV-7"] = f"{lv_titles['LV-7']} (n = {n})"

    n_chau = int((df["doan_soi_luc_chon"] == "doan_chau").sum())
    n_sat_bq = int((df["doan_soi_luc_chon"] == "doan_sat_bang_quang").sum())

    tables["LV-1"] = md_table(
        lv_titles["LV-1"],
        ["Đặc điểm người bệnh", "n/N", "%", "Tóm tắt", "KTC 95%"],
        [
            ["Tuổi, năm tròn", n_mau(tuoi["n"], n), "—", tuoi["hien_thi"], ktc_median_cell(tuoi, True)],
            ["Tuổi nhỏ nhất–lớn nhất", n_mau(tuoi["n"], n), "—", tuoi["min_max"], "—"],
            ["Giới nam", n_mau(n_nam, n), pct(n_nam, n), "—", "—"],
            ["Giới nữ", n_mau(n_nu, n), pct(n_nu, n), "—", "—"],
            ["Creatinin lúc chọn, µmol/L", n_mau(cr0["n"], n), "—", cr0["hien_thi"], ktc_median_cell(cr0, True)],
            ["Creatinin lúc chọn, nhỏ nhất–lớn nhất, µmol/L", n_mau(cr0["n"], n), "—", cr0["min_max"], "—"],
        ],
        extra=(
            f"Mẫu số N = {n} người bệnh. Đơn vị phân tích là người bệnh. "
            "Creatinin lúc chọn đơn vị µmol/L. Không đặt ngưỡng suy thận. "
            f"Tuổi: {tuoi['ly_do_lech']}. Creatinin lúc chọn: {cr0['ly_do_lech']}."
        ),
        n=n,
    )

    tables["LV-1B"] = md_table(
        lv_titles["LV-1B"],
        ["Đặc điểm sỏi lúc chọn", "n/N", "%", "Tóm tắt, mm", "KTC 95%"],
        [
            ["Đường kính lớn nhất lúc chọn", n_mau(n, n), "—", co0["hien_thi"], ktc_median_cell(co0, True)],
            ["Đường kính lớn nhất, nhỏ nhất–lớn nhất", n_mau(n, n), "—", co0["min_max"], "—"],
            ["Bên sỏi trái", n_mau(n_trai, n), pct(n_trai, n), "—", "—"],
            ["Bên sỏi phải", n_mau(n_phai, n), pct(n_phai, n), "—", "—"],
            ["Đoạn chậu", n_mau(n_chau, n), pct(n_chau, n), "—", "—"],
            ["Đoạn sát bàng quang", n_mau(n_sat_bq, n), pct(n_sat_bq, n), "—", "—"],
        ],
        extra=(
            "Bên sỏi chỉ trái hoặc phải trên CT lúc chọn. "
            "Đoạn xa gồm đoạn chậu và đoạn sát bàng quang. "
            f"Đường kính lớn nhất là biến phân tích chính, đơn vị mm. Quy tắc lệch đường kính: {co0['ly_do_lech']}."
        ),
        n=n,
    )

    tables["LV-2"] = md_table(
        lv_titles["LV-2"],
        ["Chỉ số đo CT", "n/N", "%", "Tóm tắt, mm", "KTC 95%"],
        [
            ["Chiều rộng lúc chọn, toàn mẫu", n_mau(rong0["n"], n), "—", rong0["hien_thi"], ktc_median_cell(rong0, True)],
            ["Chiều rộng lúc chọn, nhỏ nhất–lớn nhất", n_mau(rong0["n"], n), "—", rong0["min_max"], "—"],
            ["Chiều rộng sau theo dõi, nhóm chưa ra", n_mau(rong1["n"], n_fail), "—", rong1["hien_thi"], "—"],
        ],
        extra=(
            f"Mẫu số lúc chọn N = {n}. Mẫu số sau theo dõi là nhóm chưa ra n = {n_fail}. "
            f"Dữ liệu kỹ thuật kiểm toán nội bộ: CT dạng A × B lúc chọn {n_mau(n_axb0, n)}; đủ chiều dài và chiều rộng lúc chọn {n_mau(n_hai_chieu0, n)}. "
            "Khi CT dạng A × B, chiều dài bằng đường kính lớn nhất; không lấy trung bình hai kích thước."
        ),
        n=n,
    )

    n_tamsu = int((df["dung_tamsulosin_0_4mg"] == 1).sum())
    n_hotro = int((df["dung_thuoc_ho_tro_dao_thai_soi_khac"] == 1).sum())
    tables["LV-3"] = md_table(
        lv_titles["LV-3"],
        ["Nội dung", "n/N", "%", "Tóm tắt", "KTC 95%"],
        [
            ["Dùng tamsulosin 0,4 mg mỗi ngày", n_mau(n_tamsu, n), pct(n_tamsu, n), "—", "—"],
            ["Có dùng giảm đau khi đau", n_mau(n_pain, n), pct(n_pain, n), "—", "—"],
            ["Số lần đặt Voltaren 100 mg hậu môn", n_mau(voltaren["n"], n), "—", voltaren["hien_thi"], ktc_median_cell(voltaren, True)],
            ["Chuyển ngoại khoa vì đặt Voltaren lần thứ 3 trong ngày", n_mau(n_switch, n), pct(n_switch, n), "—", "—"],
        ],
        extra=(
            f"Bảng dùng thuốc toàn mẫu. Mẫu số N = {n}. Dùng thuốc hỗ trợ đào thải sỏi khác: {n_mau(n_hotro, n)}. "
            "Voltaren 100 mg đặt hậu môn, tối đa 2 lần mỗi ngày; cần lần thứ 3 trong ngày thì chuyển ngoại khoa. "
            f"Số lần đặt: {voltaren['ly_do_lech']}. Khoảng nhỏ nhất–lớn nhất: {voltaren['min_max']}."
        ),
        n=n,
    )

    tables["LV-4"] = md_table(
        lv_titles["LV-4"],
        ["Kết cục", "n/N", "%", "KTC 95% tỷ lệ"],
        [
            ["Sỏi đã đào thải khi CT không còn sỏi niệu quản", n_mau(n_pass, n), pct(n_pass, n), wilson_ci_pct(n_pass, n)],
            ["Sỏi chưa đào thải", n_mau(n_fail, n), pct(n_fail, n), "—"],
        ],
        extra=(
            f"Mẫu số N = {n}. Một KTC 95% Wilson gắn tỷ lệ sỏi đã đào thải. "
            "Ngày báo không thay CT. "
            f"Có {n_mau(n_early, n)} người bệnh báo ra trước 1 tháng; trong đó {n_mau(n_report_ct_remain, n)} CT còn sỏi nên không ghi đã đào thải."
        ),
        n=n,
    )

    male_pass, male_fail, female_pass, female_fail, p_gender = compare_pass_rate(df, "gioi", "nam", "nu")
    pelvic_pass, pelvic_fail, vj_pass, vj_fail, p_segment = compare_pass_rate(df, "doan_soi_luc_chon", "doan_chau", "doan_sat_bang_quang")
    lt5_pass, lt5_fail, ge5_pass, ge5_fail, p_size = compare_pass_rate(df, "tang_co", "< 5 mm", "5 đến < 10 mm")
    tables["LV-4B"] = md_table(
        lv_titles["LV-4B"],
        ["Nhóm so sánh", "Đã đào thải n/N (%)", "Chưa đào thải n/N (%)", "p (kiểm định)"],
        [
            ["Nam", f"{n_mau(male_pass, n_nam)} ({pct(male_pass, n_nam)}%)", f"{n_mau(male_fail, n_nam)} ({pct(male_fail, n_nam)}%)", p_gender],
            ["Nữ", f"{n_mau(female_pass, n_nu)} ({pct(female_pass, n_nu)}%)", f"{n_mau(female_fail, n_nu)} ({pct(female_fail, n_nu)}%)", "—"],
            ["Đoạn chậu", f"{n_mau(pelvic_pass, n_chau)} ({pct(pelvic_pass, n_chau)}%)", f"{n_mau(pelvic_fail, n_chau)} ({pct(pelvic_fail, n_chau)}%)", p_segment],
            ["Đoạn sát bàng quang", f"{n_mau(vj_pass, n_sat_bq)} ({pct(vj_pass, n_sat_bq)}%)", f"{n_mau(vj_fail, n_sat_bq)} ({pct(vj_fail, n_sat_bq)}%)", "—"],
            ["Đường kính < 5 mm", f"{n_mau(lt5_pass, n_lt5)} ({pct(lt5_pass, n_lt5)}%)", f"{n_mau(lt5_fail, n_lt5)} ({pct(lt5_fail, n_lt5)}%)", p_size],
            ["Đường kính 5 đến < 10 mm", f"{n_mau(ge5_pass, n_ge5)} ({pct(ge5_pass, n_ge5)}%)", f"{n_mau(ge5_fail, n_ge5)} ({pct(ge5_fail, n_ge5)}%)", "—"],
        ],
        extra=(
            "Bảng này chỉ để tham khảo trình bày trên dữ liệu SIM, không dùng để kết luận nghiên cứu thật. "
            "Kiểm định ưu tiên Fisher exact khi bảng 2×2 có ô nhỏ (< 5); nếu không thì Chi-square Pearson. "
            "n nhỏ nên công suất kiểm định thấp và p chỉ có ý nghĩa mô tả."
        ),
        n=n,
    )

    lv5_rows = [
        [
            "Số ngày đến ngày CT xác nhận, nhóm đã đào thải",
            n_mau(days["n"], n),
            pct(days["n"], n),
            days["hien_thi"],
            ktc_median_cell(days, True),
            days["min_max"],
        ],
    ]
    for moc in (7, 14, 21, 30):
        k = int((days_s <= moc).sum())
        lv5_rows.append([f"Tích lũy đến ngày {moc}", n_mau(k, n), pct(k, n), "—", "—", "—"])
    tables["LV-5"] = md_table(
        lv_titles["LV-5"],
        ["Chỉ số", "n/N toàn bộ", "% tích lũy", "Tóm tắt, ngày", "KTC 95% trung vị", "Nhỏ nhất–lớn nhất, ngày"],
        lv5_rows,
        extra=(
            f"Hàng số ngày đọc theo nhóm đã đào thải (n = {n_pass}), biểu diễn đồng thời n/N toàn mẫu để theo dõi tỷ lệ tích lũy. "
            "Số ngày và mốc lấy ngày CT xác nhận, không lấy ngày báo. Đây là đếm tích lũy, không phải Kaplan–Meier."
        ),
        n=n,
    )

    dco = summaries["dco"]
    co_sau = summaries["co_sau"]
    giam = int((unpassed["thay_doi_co_mm"] < 0).sum())
    tang = int((unpassed["thay_doi_co_mm"] > 0).sum())
    giu = int((unpassed["thay_doi_co_mm"] == 0).sum())
    tables["LV-6"] = md_table(
        lv_titles["LV-6"],
        ["Sỏi chưa ra", "n/N chưa ra", "%", "Tóm tắt, mm"],
        [
            ["Còn đoạn xa", n_mau(n_xa, n_fail), pct(n_xa, n_fail), "—"],
            ["Chuyển sang đoạn gần", n_mau(n_gan, n_fail), pct(n_gan, n_fail), "—"],
            ["Đường kính lớn nhất sau theo dõi", n_mau(co_sau["n"], n_fail), "—", dau_tru_trinh_bay(co_sau["hien_thi"])],
            ["Thay đổi đường kính lớn nhất", n_mau(dco["n"], n_fail), "—", dau_tru_trinh_bay(dco["hien_thi"])],
            ["Đường kính giảm", n_mau(giam, n_fail), pct(giam, n_fail), "—"],
            ["Đường kính không đổi", n_mau(giu, n_fail), pct(giu, n_fail), "—"],
            ["Đường kính tăng", n_mau(tang, n_fail), pct(tang, n_fail), "—"],
        ],
        extra=(
            f"Mẫu số nhóm chưa ra n = {n_fail} người bệnh. Vị trí và đường kính lấy trên CT kết cục khi còn sỏi. "
            f"Đường kính giảm {giam} người bệnh, không đổi {giu}, tăng {tang}. "
            "Đường kính lúc chọn của toàn mẫu xem tại bảng đặc điểm sỏi."
        ),
        n=n,
    )

    tables["LV-7"] = md_table(
        lv_titles["LV-7"],
        ["Khoảng theo dõi", "Tóm tắt", "KTC 95% trung vị", "Nhỏ nhất–lớn nhất", "n/N", "%"],
        [
            ["Toàn bộ: đến ngày CT kết cục, ngày", khoang["hien_thi"], ktc_median_cell(khoang, True), khoang["min_max"], n_mau(n, n), "—"],
            ["CT kết cục ở ngày 30", "—", "—", "—", n_mau(n_du_30, n), pct(n_du_30, n)],
            ["CT kết cục trước ngày 30 vì báo ra sớm", "—", "—", "—", n_mau(n_truoc_30, n), pct(n_truoc_30, n)],
            ["Creatinin ngày CT kết cục, µmol/L", cr1["hien_thi"], ktc_median_cell(cr1, True), cr1["min_max"], n_mau(cr1["n"], n), "—"],
        ],
        extra=(
            "Khoảng theo dõi tách khỏi số ngày đến ngày CT xác nhận sỏi đã ra. "
            "Mốc là ngày CT kết cục, không phải ngày báo. "
            f"Nhóm chưa ra theo dõi riêng: {fail_tom_tat}; nhỏ nhất–lớn nhất {fail_minmax} ngày. "
            f"{khoang['ly_do_lech']}. Creatinin ngày CT kết cục: {cr1['ly_do_lech']}."
        ),
        n=n,
    )

    for key, fname, _title in TABLES + LV_TABLES:
        write_text(out_dir / fname, tables[key])

    save_hist(df["tuoi_nam"], "SIM — Tuổi năm tròn lúc chọn vào", "Tuổi (năm tròn)", out_dir / "hinh-3-1-tuoi.png")
    save_bar(["Nam", "Nữ"], [n_nam, n_nu], "SIM — Giới lúc chọn vào", out_dir / "hinh-3-2-gioi.png")
    save_hist(df["co_soi_luc_chon_mm"], "SIM — Đường kính lớn nhất lúc chọn trên CT không cản quang (mm)", "Đường kính lớn nhất (mm)", out_dir / "hinh-3-3-co-soi-luc-chon.png")
    save_bar(["Đã ra", "Chưa ra"], [n_pass, n_fail], "SIM — Sỏi đã ra trong 1 tháng", out_dir / "hinh-3-4-soi-da-ra.png")
    save_hist(passed["so_ngay_den_khi_soi_ra"], "SIM — Số ngày đến khi sỏi ra", "Số ngày", out_dir / "hinh-3-5-so-ngay-soi-ra.png")
    save_bar(["Giữ đoạn xa", "Chuyển đoạn gần"], [n_xa, n_gan], "SIM — Vị trí còn lại khi sỏi chưa ra", out_dir / "hinh-3-6-doi-doan.png")
    save_hist(unpassed["co_soi_sau_theo_doi_mm"], "SIM — Đường kính lớn nhất còn lại sau 1 tháng (mm)", "Đường kính lớn nhất (mm)", out_dir / "hinh-3-7-co-soi-sau.png")
    save_hist(unpassed["thay_doi_co_mm"], "SIM — Thay đổi đường kính lớn nhất khi chưa ra (mm)", "Thay đổi đường kính lớn nhất (mm)", out_dir / "hinh-3-8-doi-co.png")
    save_bar(["Có giảm đau", "Không giảm đau"], [n_pain, n - n_pain], "SIM — Dùng giảm đau khi đau", out_dir / "hinh-3-9-giam-dau.png")
    save_bar(
        ["Đến ngày 7", "Đến ngày 14", "Đến ngày 21", "Đến ngày 30"],
        [int((days_s <= d).sum()) for d in (7, 14, 21, 30)],
        "SIM — Số sỏi đã ra tích lũy theo mốc ngày",
        out_dir / "hinh-3-10-moc-tich-luy.png",
    )

    ci_pass = wilson_ci(n_pass, n)
    values = {
        "n_sim": n,
        "n_sim_hien_thi": str(n),
        "nen.tuoi": {k: tuoi[k] for k in tuoi if k != "hinh_phan_bo"} | {"hinh_phan_bo": tuoi["hinh_phan_bo"]},
        "nen.tuoi_hien_thi": tuoi["hien_thi"],
        "nen.tuoi_ktc95": ((tuoi.get("ktc_trung_vi") or {}).get("hien_thi") or "—"),
        "nen.co_soi_luc_chon_mm": co0,
        "nen.co_soi_hien_thi": co0["hien_thi"],
        "ket_cuc.soi_da_ra.n": n_pass,
        "ket_cuc.soi_da_ra_hien_thi": f"{n_mau(n_pass, n)} ({pct(n_pass, n)}%)",
        "ket_cuc.soi_da_ra.ktc95_wilson": wilson_ci_pct(n_pass, n),
        "ket_cuc.soi_chua_ra.n": n_fail,
        "ket_cuc.soi_chua_ra_hien_thi": f"{n_mau(n_fail, n)} ({pct(n_fail, n)}%)",
        "ket_cuc.so_ngay_den_khi_soi_ra": days,
        "ket_cuc.so_ngay_hien_thi": days["hien_thi"],
        "theo_doi.khoang": khoang,
        "theo_doi.khoang_hien_thi": khoang["hien_thi"],
        "nen.nam.n": n_nam,
        "nen.nu.n": n_nu,
        "nen.nam_hien_thi": f"{n_mau(n_nam, n)} ({pct(n_nam, n)}%)",
        "nen.nu_hien_thi": f"{n_mau(n_nu, n)} ({pct(n_nu, n)}%)",
        "nen.nam.ktc95_wilson": wilson_ci_pct(n_nam, n),
        "nen.nu.ktc95_wilson": wilson_ci_pct(n_nu, n),
        "nen.giam_dau.n": n_pain,
        "nen.giam_dau_hien_thi": f"{n_mau(n_pain, n)} ({pct(n_pain, n)}%)",
        "nen.giam_dau.ktc95_wilson": wilson_ci_pct(n_pain, n),
        "nen.co_duoi_5mm_hien_thi": f"{n_mau(n_lt5, n)} ({pct(n_lt5, n)}%)",
        "ket_cuc.soi_chua_ra.ktc95_wilson": wilson_ci_pct(n_fail, n),
        "ket_cuc.con_doan_xa_hien_thi": f"{n_mau(n_xa, n_fail)} ({pct(n_xa, n_fail)}%) trong nhóm chưa ra",
        "ket_cuc.chuyen_doan_gan_hien_thi": f"{n_mau(n_gan, n_fail)} ({pct(n_gan, n_fail)}%) trong nhóm chưa ra",
        "chua_ra.co_luc_chon_hien_thi": co_fail["hien_thi"],
        "chua_ra.co_sau_hien_thi": summaries["co_sau"]["hien_thi"],
        "chua_ra.thay_doi_co_hien_thi": summaries["dco"]["hien_thi"],
        "lv.thay_doi_co_hien_thi": dau_tru_trinh_bay(summaries["dco"]["hien_thi"]),
    }
    if days.get("ktc_trung_vi"):
        values["ket_cuc.so_ngay_ktc95"] = days["ktc_trung_vi"]["hien_thi"]
    if tuoi.get("ktc_trung_vi"):
        values["nen.tuoi_ktc95"] = tuoi["ktc_trung_vi"]["hien_thi"]
    if khoang.get("ktc_trung_vi"):
        values["theo_doi.khoang_ktc95"] = khoang["ktc_trung_vi"]["hien_thi"]
    if co0.get("ktc_trung_vi"):
        values["nen.co_soi_ktc95"] = co0["ktc_trung_vi"]["hien_thi"]
    values.setdefault("nen.co_soi_ktc95", "—")
    values.setdefault("nen.tuoi_ktc95", "—")
    values.setdefault("ket_cuc.so_ngay_ktc95", "—")
    values.setdefault("theo_doi.khoang_ktc95", "—")
    values["nen.co_soi_min_max"] = co0["min_max"]
    values["nen.co_duoi_5mm.ktc95_wilson"] = wilson_ci_pct(n_lt5, n)
    values["nen.co_tu_5mm_hien_thi"] = f"{n_mau(n_ge5, n)} ({pct(n_ge5, n)}%)"
    values["nen.tuoi_min_max"] = tuoi["min_max"]
    values["nen.co_soi_ly_do_lech"] = str(co0.get("ly_do_lech") or "")
    values["nen.co_soi_hinh"] = str(co0.get("hinh_phan_bo") or "")

    def ty_le(k: int, denom: int) -> str:
        return f"{n_mau(k, denom)} ({pct(k, denom)}%)"

    n_age = {}
    for key, token in [("19–40", "19_40"), ("41–60", "41_60"), ("≥ 61", "ge61")]:
        sub = df[df["nhom_tuoi"] == key]
        ns = int(len(sub))
        n_age[token] = ns
        values[f"nen.tuoi_{token}.n"] = str(ns)
        values[f"nen.tuoi_{token}_hien_thi"] = ty_le(ns, n)
        k_pass_age = int((sub["soi_da_ra"] == 1).sum())
        values[f"ket_cuc.da_ra_tuoi_{token}_hien_thi"] = ty_le(k_pass_age, ns)
        values[f"mo_ta.tuoi_{token}_hien_thi"] = summaries[f"tuoi_{token}"]["hien_thi"]
        values[f"mo_ta.co_{token}_hien_thi"] = summaries[f"co_{token}"]["hien_thi"]

    values["mo_ta.tuoi_nam_hien_thi"] = summaries["tuoi_nam"]["hien_thi"]
    values["mo_ta.tuoi_nu_hien_thi"] = summaries["tuoi_nu"]["hien_thi"]
    values["mo_ta.co_nam_hien_thi"] = summaries["co_nam"]["hien_thi"]
    values["mo_ta.co_nu_hien_thi"] = summaries["co_nu"]["hien_thi"]
    values["mo_ta.co_pass_hien_thi"] = summaries["co_pass"]["hien_thi"]
    values["mo_ta.co_fail_hien_thi"] = summaries["co_fail"]["hien_thi"]
    values["mo_ta.days_lt5_hien_thi"] = days_lt5["hien_thi"]
    values["mo_ta.days_ge5_hien_thi"] = days_ge5["hien_thi"]

    n_pass_nam = int(((df["gioi"] == "nam") & (df["soi_da_ra"] == 1)).sum())
    n_pass_nu = int(((df["gioi"] == "nu") & (df["soi_da_ra"] == 1)).sum())
    values["ket_cuc.da_ra_nam_hien_thi"] = ty_le(n_pass_nam, n_nam)
    values["ket_cuc.da_ra_nu_hien_thi"] = ty_le(n_pass_nu, n_nu)
    n_pass_lt5 = int(((df["tang_co"] == "< 5 mm") & (df["soi_da_ra"] == 1)).sum())
    n_pass_ge5 = int(((df["tang_co"] == "5 đến < 10 mm") & (df["soi_da_ra"] == 1)).sum())
    values["ket_cuc.da_ra_co_lt5_hien_thi"] = ty_le(n_pass_lt5, n_lt5)
    values["ket_cuc.da_ra_co_ge5_hien_thi"] = ty_le(n_pass_ge5, n_ge5)
    n_pass_pain = int(((df["dung_giam_dau_khi_dau"] == 1) & (df["soi_da_ra"] == 1)).sum())
    n_pass_nopain = int(((df["dung_giam_dau_khi_dau"] == 0) & (df["soi_da_ra"] == 1)).sum())
    values["ket_cuc.da_ra_giam_dau_hien_thi"] = ty_le(n_pass_pain, n_pain)
    values["ket_cuc.da_ra_khong_giam_dau_hien_thi"] = ty_le(n_pass_nopain, n - n_pain)
    values["nen.khong_giam_dau_hien_thi"] = ty_le(n - n_pain, n)
    values["nen.ben_trai_hien_thi"] = ty_le(n_trai, n)
    values["nen.ben_phai_hien_thi"] = ty_le(n_phai, n)
    values["nen.doan_chau_hien_thi"] = ty_le(n_chau, n)
    values["nen.doan_sat_bang_quang_hien_thi"] = ty_le(n_sat_bq, n)
    values["nen.creatinin_luc_chon_hien_thi"] = cr0["hien_thi"]
    values["nen.creatinin_luc_chon_ktc95"] = ktc_median_cell(cr0, True)
    values["theo_doi.creatinin_ngay_ct_hien_thi"] = cr1["hien_thi"]
    values["theo_doi.creatinin_ngay_ct_ktc95"] = ktc_median_cell(cr1, True)
    values["nen.voltaren_hien_thi"] = voltaren["hien_thi"]
    values["nen.voltaren_ktc95"] = ktc_median_cell(voltaren, True)
    values["nen.chuyen_voltaren_lan_3_hien_thi"] = ty_le(n_switch, n)

    n_chon_dat = int((df["tc_chon_soi_doan_xa_duoi_10mm"] == 1).sum())
    n_loai = int((df["tc_loai_chi_dinh_lay_soi"] == 1).sum())
    n_hotro = int((df["dung_thuoc_ho_tro_dao_thai_soi_khac"] == 1).sum())
    values["tuan_thu.chon_doan_xa_hien_thi"] = ty_le(n_chon_dat, n)
    values["tuan_thu.loai_lay_soi_hien_thi"] = ty_le(n_loai, n)
    values["tuan_thu.thuoc_ho_tro_hien_thi"] = ty_le(n_hotro, n)
    values["tuan_thu.tamsulosin_hien_thi"] = ty_le(int((df["dung_tamsulosin_0_4mg"] == 1).sum()), n)

    for moc in (7, 14, 21, 30):
        k = int((days_s <= moc).sum())
        values[f"ket_cuc.tich_luy_ngay_{moc}_hien_thi"] = ty_le(k, n)
        values[f"ket_cuc.tich_luy_ngay_{moc}_trong_da_ra"] = ty_le(k, n_pass)

    values["ket_cuc.da_ra_toan_bo_hien_thi"] = ty_le(n_pass, n)
    values["ket_cuc.con_doan_xa_toan_bo_hien_thi"] = ty_le(n_xa, n)
    values["ket_cuc.chuyen_doan_gan_toan_bo_hien_thi"] = ty_le(n_gan, n)
    values["theo_doi.du_30_hien_thi"] = ty_le(n_du_30, n)
    values["theo_doi.truoc_30_hien_thi"] = ty_le(n_truoc_30, n)
    values["n_pass_hien_thi"] = str(n_pass)
    values["n_fail_hien_thi"] = str(n_fail)
    values["do_ct.hai_chieu_luc_chon_hien_thi"] = ty_le(n_hai_chieu0, n)
    values["do_ct.axb_luc_chon_hien_thi"] = ty_le(n_axb0, n)
    values["do_ct.chieu_dai_hien_thi"] = dai0["hien_thi"]
    values["do_ct.chieu_rong_hien_thi"] = rong0["hien_thi"]
    values["do_ct.chieu_dai_ktc95"] = ktc_median_cell(dai0, True)
    values["do_ct.chieu_rong_ktc95"] = ktc_median_cell(rong0, True)
    values["do_ct.chieu_dai_ly_do"] = str(dai0.get("ly_do_lech") or "")
    values["do_ct.chieu_rong_ly_do"] = str(rong0.get("ly_do_lech") or "")
    values["do_ct.hai_chieu_chua_ra_hien_thi"] = ty_le(n_hai_chieu1, n_fail)
    values["do_ct.chieu_dai_sau_hien_thi"] = dai1["hien_thi"]
    values["do_ct.chieu_rong_sau_hien_thi"] = rong1["hien_thi"]

    results = {
        "data_version": DATA_VERSION,
        "profile": "SIM",
        "nhan": "SIM / mô phỏng",
        "canh_bao": footnote(n),
        "source": str(SIM_LOCK["source"]),
        "dictionary": "data/dictionaries/bien-so-tamsulosin.yaml",
        "seed": SIM_LOCK.get("seed"),
        "n_sim": n,
        "n_sim_khong_phai_co_mau_nghien_cuu": True,
        "analyzed_on": date.today().isoformat(),
        "khong_kiem_dinh_so_sanh": True,
        "khong_p_value": True,
        "ktc_mot_ty_le": WILSON_NAME,
        "ktc_mot_trung_vi": MEDIAN_CI_NAME,
        "lam_tron": "một chữ số thập phân, nửa lên",
        "so_bang": len(TABLES),
        "so_bang_lv": len(LV_TABLES),
        "table_titles": {k: t for k, _, t in TABLES + LV_TABLES},
        "values": values,
        "tables": {**files, **{k: f for k, f, _ in LV_TABLES}},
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
        "hinh_phan_bo": phan_bo_files,
        "phan_bo_theo_bieu_do": {k: bool(v["bieu_do_lech"]) for k, v in decisions.items()},
        "quyet_dinh_lech": decisions,
        "wilson_ci_soi_da_ra": None if ci_pass is None else {"lo": ci_pass[0], "hi": ci_pass[1]},
    }
    write_text(out_dir / "results.json", json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    return results


def write_report(results: dict, out_dir: Path) -> Path:
    report = ROOT / "analysis" / "reports" / "C-T12-bang-ket-qua-sim.md"
    n = results["n_sim"]
    lines = [
        f"# C-T18 — Bảng kết quả mô phỏng {DATA_VERSION} theo định nghĩa đã chốt",
        "",
        footnote(n),
        "",
        f"- Nguồn khóa: `{results['source']}`",
        f"- Dictionary: `{results['dictionary']}`",
        f"- Seed: `{results['seed']}`; n_sim = {n} — không phải cỡ mẫu nghiên cứu",
        "- Bảng mô tả chính không kiểm định so sánh. Có một bảng so sánh tỷ lệ theo nhóm với giá trị p tham khảo trên dữ liệu SIM.",
        f"- KTC 95% một tỷ lệ: {WILSON_NAME}. KTC 95% một trung vị: {MEDIAN_CI_NAME}. Không so sánh tầng.",
        f"- Làm tròn: {results['lam_tron']}.",
        f"- Số bảng: {results['so_bang']}",
        "- Hình phân phối từng chuỗi: `hinh-phan-bo-*.png` trong cùng bundle.",
        "",
        "## Danh mục bảng",
        "",
    ]
    for _key, fname, title in TABLES:
        lines.append(f"- {title} — `analysis/outputs/{DATA_VERSION}/{fname}`")
    lines += ["", "## Bộ gọn LV", ""]
    for _key, fname, title in LV_TABLES:
        lines.append(f"- {title} — `analysis/outputs/{DATA_VERSION}/{fname}`")
    lines += ["", "Bảng cắt tầng 3.3, 3.4, 3.8–3.12, 3.17 giữ trong bundle để kiểm toán nội bộ.", "", "## Nội dung bảng", ""]
    for _key, fname, title in TABLES + LV_TABLES:
        body = (out_dir / fname).read_text(encoding="utf-8")
        body_lines = body.splitlines()
        if body_lines and body_lines[0].startswith("Bảng "):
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
    dictionary = load_dictionary()
    df = pd.read_csv(args.infile)
    results = analyze(df, args.out_dir, dictionary)
    report = write_report(results, args.out_dir)
    print("CẢNH BÁO: mọi số là SIM / mô phỏng — không phải kết quả nghiên cứu thật.")
    print(f"Wrote {results['so_bang']} tables to {args.out_dir}")
    print(f"Wrote {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
