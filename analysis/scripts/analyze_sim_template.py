#!/usr/bin/env python3
"""Mẫu phân tích dataset mô phỏng (Phase C) — topic-agnostic.

Đọc CSV SIM → ghi:
  - analysis/reports/<slug>-sim-bang-ket-qua.md
  - analysis/outputs/<data_version>/results.json
  - analysis/outputs/<data_version>/bang-3-1.md (ví dụ)

Ví dụ:
  python3 analysis/scripts/analyze_sim_template.py \\
    --in data/sim/demo-sim.csv --data-version sim-v0.1
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]


def analyze(df: pd.DataFrame) -> dict:
    d = df.copy()
    a = d[d["nhom_gan"] == "A"]
    b = d[d["nhom_gan"] == "B"]
    sa, na = int(a["thanh_cong"].sum()), len(a)
    sb, nb = int(b["thanh_cong"].sum()), len(b)
    table = [[sa, na - sa], [sb, nb - sb]]
    chi2, p_chi, _, _ = stats.chi2_contingency(table)
    oddsratio, p_fisher = stats.fisher_exact(table)
    return {
        "n": len(d),
        "n_a": na,
        "n_b": nb,
        "success_a": sa,
        "success_b": sb,
        "rate_a": round(sa / na, 4) if na else None,
        "rate_b": round(sb / nb, 4) if nb else None,
        "chi2": round(float(chi2), 4),
        "p_chi2": round(float(p_chi), 6),
        "or_fisher": round(float(oddsratio), 4),
        "p_fisher": round(float(p_fisher), 6),
    }


def write_table_md(stats_d: dict) -> str:
    ra = f"{100 * stats_d['rate_a']:.1f}" if stats_d["rate_a"] is not None else "—"
    rb = f"{100 * stats_d['rate_b']:.1f}" if stats_d["rate_b"] is not None else "—"
    lines = [
        "| Nhóm | n | Thành công | Tỷ lệ (%) |",
        "| --- | ---: | ---: | ---: |",
        f"| A | {stats_d['n_a']} | {stats_d['success_a']} | {ra} |",
        f"| B | {stats_d['n_b']} | {stats_d['success_b']} | {rb} |",
        f"| Chung | {stats_d['n']} | {stats_d['success_a'] + stats_d['success_b']} | — |",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Phân tích CSV SIM khung (template)")
    ap.add_argument("--in", dest="infile", type=Path, required=True)
    ap.add_argument("--data-version", default="sim-v0.1")
    ap.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Markdown báo cáo (mặc định analysis/reports/<version>-bang.md)",
    )
    args = ap.parse_args()

    df = pd.read_csv(args.infile)
    stats_d = analyze(df)
    table_md = write_table_md(stats_d)

    out_dir = ROOT / "analysis" / "outputs" / args.data_version
    out_dir.mkdir(parents=True, exist_ok=True)
    results = {
        "data_version": args.data_version,
        "profile": "SIM",
        "source": str(args.infile.relative_to(ROOT)) if args.infile.is_absolute() else str(args.infile),
        "analyzed_on": date.today().isoformat(),
        "values": {
            "n": stats_d["n"],
            "muc_tieu2.or_fisher": stats_d["or_fisher"],
            "muc_tieu2.p_fisher": stats_d["p_fisher"],
            "muc_tieu2.chi2": stats_d["chi2"],
            "muc_tieu2.p_chi2": stats_d["p_chi2"],
            "muc_tieu2.rate_a_pct": round(100 * stats_d["rate_a"], 1) if stats_d["rate_a"] is not None else None,
            "muc_tieu2.rate_b_pct": round(100 * stats_d["rate_b"], 1) if stats_d["rate_b"] is not None else None,
        },
        "tables": {"3.1": "bang-3-1.md"},
    }
    (out_dir / "results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out_dir / "bang-3-1.md").write_text(table_md + "\n", encoding="utf-8")

    report_path = args.report or (ROOT / "analysis" / "reports" / f"{args.data_version}-bang.md")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report = "\n".join(
        [
            f"# Báo cáo phân tích — {args.data_version} (SIM)",
            "",
            "> **CẢNH BÁO:** Dữ liệu mô phỏng — không dùng làm kết luận nghiên cứu cuối cùng.",
            "",
            f"- Nguồn: `{results['source']}`",
            f"- `n` = **{stats_d['n']}**",
            f"- Fisher OR = {stats_d['or_fisher']}, p = {stats_d['p_fisher']}",
            "",
            "## Bảng 3.1 (mẫu)",
            "",
            table_md,
        ]
    )
    report_path.write_text(report + "\n", encoding="utf-8")

    print(f"Wrote {out_dir / 'results.json'}")
    print(f"Wrote {out_dir / 'bang-3-1.md'}")
    print(f"Wrote {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
