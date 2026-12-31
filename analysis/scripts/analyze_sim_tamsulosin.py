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

# Quyết định phân bố ghi sau khi xem biểu đồ tần suất (protocol: lệch → trung vị).
# True = biểu đồ cho thấy lệch, dùng trung vị (kèm khoảng tứ phân vị).
SKEW_FROM_CHART = {
    "tuoi_nam": True,  # biểu đồ tuổi lệch, đỉnh ở nhóm trẻ hơn
    "co_soi_luc_chon_mm": False,
    "so_ngay_den_khi_soi_ra": True,  # biểu đồ số ngày dồn về phía ngày dài hơn
    "co_soi_sau_theo_doi_mm": True,  # biểu đồ cỡ sau theo dõi lệch phải
    "thay_doi_co_mm": True,  # biểu đồ đổi cỡ lệch về phía giảm
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state() -> dict:
    with DEFAULT_STATE.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def verify_lock(csv_path: Path) -> dict:
    state = load_state()
    sim = (state.get("locks") or {}).get("sim") or {}
    var = (state.get("locks") or {}).get("variables") or {}
    if sim.get("status") != "LOCKED" or var.get("status") != "LOCKED":
        raise SystemExit("LOCK-VAR hoặc LOCK-SIM chưa LOCKED")
    if sim.get("version") != DATA_VERSION:
        raise SystemExit(f"LOCK-SIM version {sim.get('version')!r} ≠ {DATA_VERSION}")
    digest = sha256_file(csv_path)
    if digest != sim.get("sha256"):
        raise SystemExit("Checksum CSV lệch LOCK-SIM")
    if sim.get("depends_on") != var.get("version"):
        raise SystemExit("LOCK-SIM depends_on không khớp LOCK-VAR")
    return state


def fmt_num(x: float, digits: int = 1) -> str:
    return f"{x:.{digits}f}"


def summarize_continuous(series: pd.Series, skewed: bool) -> dict:
    s = pd.to_numeric(series, errors="coerce").dropna()
    n = int(s.shape[0])
    if n == 0:
        return {"n": 0, "phuong_phap": None}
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
        out["tom_tat"] = (
            f"SIM trung bình {fmt_num(out['mean'])} ± {fmt_num(out['sd'])}"
        )
    return out


def count_prop(n_event: int, n: int) -> dict:
    pct = (100.0 * n_event / n) if n else None
    return {
        "n": n_event,
        "mau_so": n,
        "ty_le_pct": None if pct is None else round(pct, 1),
        "nhan": "SIM / mô phỏng",
    }


def save_hist(series: pd.Series, title: str, xlabel: str, path: Path) -> None:
    s = pd.to_numeric(series, errors="coerce").dropna()
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.hist(s, bins=min(8, max(4, int(np.sqrt(len(s)) + 1))), color="#4C78A8", edgecolor="white")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Số dòng SIM")
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def save_bar(labels: list[str], values: list[int], title: str, ylabel: str, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.bar(labels, values, color="#4C78A8")
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    for i, v in enumerate(values):
        ax.text(i, v, str(v), ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join([SIM_BANNER, "", line, sep, *body, ""])


def write_text(path: Path, text: str) -> None:
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def analyze(df: pd.DataFrame, out_dir: Path) -> dict:
    if not (df["nhan_du_lieu"] == "SIM").all():
        raise SystemExit("CSV có dòng không gắn nhãn SIM")
    n = int(len(df))
    passed = df[df["soi_da_ra"] == 1]
    unpassed = df[df["soi_da_ra"] == 0]
    n_pass = int(len(passed))
    n_fail = int(len(unpassed))

    tuoi = summarize_continuous(df["tuoi_nam"], SKEW_FROM_CHART["tuoi_nam"])
    co0 = summarize_continuous(df["co_soi_luc_chon_mm"], SKEW_FROM_CHART["co_soi_luc_chon_mm"])
    ngay = summarize_continuous(passed["so_ngay_den_khi_soi_ra"], SKEW_FROM_CHART["so_ngay_den_khi_soi_ra"])
    co1 = summarize_continuous(unpassed["co_soi_sau_theo_doi_mm"], SKEW_FROM_CHART["co_soi_sau_theo_doi_mm"])
    dco = summarize_continuous(unpassed["thay_doi_co_mm"], SKEW_FROM_CHART["thay_doi_co_mm"])

    n_nam = int((df["gioi"] == "nam").sum())
    n_nu = int((df["gioi"] == "nu").sum())
    n_giam_dau = int((df["dung_giam_dau_khi_dau"] == 1).sum())
    n_giu_xa = int((unpassed["thay_doi_doan"] == "giu_doan_xa").sum())
    n_gan = int((unpassed["thay_doi_doan"] == "chuyen_doan_gan").sum())
    n_con_xa = int((unpassed["vi_tri_soi_con_lai"] == "doan_xa").sum())
    n_con_gan = int((unpassed["vi_tri_soi_con_lai"] == "doan_gan").sum())

    out_dir.mkdir(parents=True, exist_ok=True)

    save_hist(
        df["tuoi_nam"],
        "SIM / mô phỏng — Phân bố tuổi (năm tròn)",
        "Tuổi (năm tròn)",
        out_dir / "hinh-3-1-tuoi.png",
    )
    save_bar(
        ["Nam (SIM)", "Nữ (SIM)"],
        [n_nam, n_nu],
        "SIM / mô phỏng — Giới",
        "Số dòng SIM",
        out_dir / "hinh-3-2-gioi.png",
    )
    save_hist(
        df["co_soi_luc_chon_mm"],
        "SIM / mô phỏng — Cỡ sỏi lúc chọn (mm)",
        "Cỡ sỏi (mm)",
        out_dir / "hinh-3-3-co-soi-luc-chon.png",
    )
    save_bar(
        ["Đã ra (SIM)", "Chưa ra (SIM)"],
        [n_pass, n_fail],
        "SIM / mô phỏng — Sỏi đã ra",
        "Số dòng SIM",
        out_dir / "hinh-3-4-soi-da-ra.png",
    )
    save_hist(
        passed["so_ngay_den_khi_soi_ra"],
        "SIM / mô phỏng — Số ngày đến khi sỏi ra",
        "Số ngày",
        out_dir / "hinh-3-5-so-ngay-soi-ra.png",
    )
    save_bar(
        ["Giữ đoạn xa (SIM)", "Chuyển đoạn gần (SIM)"],
        [n_giu_xa, n_gan],
        "SIM / mô phỏng — Đổi đoạn khi sỏi chưa ra",
        "Số dòng SIM",
        out_dir / "hinh-3-6-doi-doan.png",
    )
    save_hist(
        unpassed["co_soi_sau_theo_doi_mm"],
        "SIM / mô phỏng — Cỡ sỏi sau theo dõi khi chưa ra (mm)",
        "Cỡ sỏi (mm)",
        out_dir / "hinh-3-7-co-soi-sau.png",
    )
    save_hist(
        unpassed["thay_doi_co_mm"],
        "SIM / mô phỏng — Thay đổi cỡ sỏi khi chưa ra (mm)",
        "Thay đổi cỡ (mm)",
        out_dir / "hinh-3-8-doi-co.png",
    )

    bang_nen = md_table(
        ["Đặc điểm (SIM)", "Tóm tắt SIM / mô phỏng"],
        [
            ["Số dòng phân tích", f"SIM n = {n} (không phải cỡ mẫu nghiên cứu)"],
            ["Tuổi, năm tròn", tuoi["tom_tat"]],
            ["Giới nam", f"SIM {n_nam}/{n} ({fmt_num(100 * n_nam / n)}%)"],
            ["Giới nữ", f"SIM {n_nu}/{n} ({fmt_num(100 * n_nu / n)}%)"],
            ["Cỡ sỏi lúc chọn, mm", co0["tom_tat"]],
            ["Dùng giảm đau khi đau", f"SIM {n_giam_dau}/{n} ({fmt_num(100 * n_giam_dau / n)}%)"],
        ],
    )
    bang_ra = md_table(
        ["Kết cục (SIM)", "Số lượng SIM", "Tỷ lệ SIM (%)"],
        [
            ["Sỏi đã ra", str(n_pass), fmt_num(100 * n_pass / n)],
            ["Sỏi chưa ra", str(n_fail), fmt_num(100 * n_fail / n)],
            ["Tổng", str(n), "100.0"],
        ],
    )
    bang_ngay = md_table(
        ["Chỉ số (SIM)", "Tóm tắt SIM / mô phỏng"],
        [
            ["Số dòng sỏi đã ra", f"SIM n = {n_pass}"],
            ["Số ngày đến khi sỏi ra", ngay["tom_tat"]],
            ["Nhỏ nhất – lớn nhất", f"SIM {fmt_num(ngay['min'], 0)}–{fmt_num(ngay['max'], 0)} ngày"],
        ],
    )
    bang_chua = md_table(
        ["Sỏi chưa ra (SIM)", "Tóm tắt SIM / mô phỏng"],
        [
            ["Số dòng sỏi chưa ra", f"SIM n = {n_fail}"],
            ["Còn đoạn xa", f"SIM {n_con_xa}/{n_fail} ({fmt_num(100 * n_con_xa / n_fail)}%)"],
            ["Chuyển đoạn gần", f"SIM {n_con_gan}/{n_fail} ({fmt_num(100 * n_con_gan / n_fail)}%)"],
            ["Cỡ sỏi sau theo dõi, mm", co1["tom_tat"]],
            ["Thay đổi cỡ, mm", dco["tom_tat"]],
        ],
    )

    write_text(out_dir / "bang-3-1-nen.md", bang_nen)
    write_text(out_dir / "bang-3-2-soi-da-ra.md", bang_ra)
    write_text(out_dir / "bang-3-3-so-ngay.md", bang_ngay)
    write_text(out_dir / "bang-3-4-soi-chua-ra.md", bang_chua)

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
        "values": {
            "n_sim": n,
            "nen.tuoi": tuoi,
            "nen.gioi_nam": count_prop(n_nam, n),
            "nen.gioi_nu": count_prop(n_nu, n),
            "nen.co_soi_luc_chon_mm": co0,
            "nen.giam_dau": count_prop(n_giam_dau, n),
            "ket_cuc.soi_da_ra": count_prop(n_pass, n),
            "ket_cuc.soi_chua_ra": count_prop(n_fail, n),
            "ket_cuc.so_ngay_den_khi_soi_ra": ngay,
            "chua_ra.giu_doan_xa": count_prop(n_giu_xa, n_fail),
            "chua_ra.chuyen_doan_gan": count_prop(n_gan, n_fail),
            "chua_ra.co_soi_sau_mm": co1,
            "chua_ra.thay_doi_co_mm": dco,
        },
        "tables": {
            "3.1": "bang-3-1-nen.md",
            "3.2": "bang-3-2-soi-da-ra.md",
            "3.3": "bang-3-3-so-ngay.md",
            "3.4": "bang-3-4-soi-chua-ra.md",
        },
        "figures": {
            "3.1": "hinh-3-1-tuoi.png",
            "3.2": "hinh-3-2-gioi.png",
            "3.3": "hinh-3-3-co-soi-luc-chon.png",
            "3.4": "hinh-3-4-soi-da-ra.png",
            "3.5": "hinh-3-5-so-ngay-soi-ra.png",
            "3.6": "hinh-3-6-doi-doan.png",
            "3.7": "hinh-3-7-co-soi-sau.png",
            "3.8": "hinh-3-8-doi-co.png",
        },
        "phan_bo_theo_bieu_do": SKEW_FROM_CHART,
    }
    write_text(out_dir / "results.json", json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    return results


def write_report(results: dict, out_dir: Path) -> Path:
    report = ROOT / "analysis" / "reports" / "C-T4-phan-tich-mo-ta-sim.md"
    v = results["values"]
    lines = [
        "# C-T4 — Phân tích mô tả dữ liệu mô phỏng",
        "",
        SIM_BANNER,
        "",
        f"- Nguồn khóa: `{results['source']}`",
        f"- `data_version`: `{results['data_version']}`",
        f"- Seed: `{results['seed']}`",
        f"- `n_sim`: **SIM {results['n_sim']}** — không phải cỡ mẫu nghiên cứu",
        "- Không kiểm định so sánh. Không có p-value.",
        "",
        "## Bảng 3.1. Đặc điểm nền (SIM / mô phỏng)",
        "",
        (out_dir / "bang-3-1-nen.md").read_text(encoding="utf-8"),
        "## Bảng 3.2. Sỏi đã ra (SIM / mô phỏng)",
        "",
        (out_dir / "bang-3-2-soi-da-ra.md").read_text(encoding="utf-8"),
        f"Tỷ lệ sỏi đã ra trên bản SIM: **SIM {v['ket_cuc.soi_da_ra']['n']}/{v['ket_cuc.soi_da_ra']['mau_so']} ({fmt_num(v['ket_cuc.soi_da_ra']['ty_le_pct'])}%)**. Đây không phải tỷ lệ đào thải thật.",
        "",
        "## Bảng 3.3. Số ngày đến khi sỏi ra (SIM / mô phỏng)",
        "",
        (out_dir / "bang-3-3-so-ngay.md").read_text(encoding="utf-8"),
        "## Bảng 3.4. Sỏi chưa ra — đổi đoạn và đổi cỡ (SIM / mô phỏng)",
        "",
        (out_dir / "bang-3-4-soi-chua-ra.md").read_text(encoding="utf-8"),
        "## Hình (SIM / mô phỏng)",
        "",
    ]
    for key, fname in results["figures"].items():
        lines.append(f"- Hình {key}: `analysis/outputs/sim-v1.0/{fname}` — nhãn SIM / mô phỏng")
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
    print(f"Wrote {args.out_dir / 'results.json'}")
    print(f"Wrote {report}")
    print(f"n_sim={results['n_sim']} seed={results['seed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
