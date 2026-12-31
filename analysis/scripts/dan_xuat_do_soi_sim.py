#!/usr/bin/env python3
"""Dẫn xuất CSV SIM theo quy tắc đo sỏi C-T9.

Đọc CSV khóa sim-v1.0. Không sinh lại số ngẫu nhiên.
Không bịa cặp kích thước A × B. Không lấy trung bình.

Quy tắc:
  - CT dạng A × B: dài = số lớn hơn; rộng = số nhỏ hơn; đường kính lớn nhất = số lớn hơn.
  - Một kích thước: đường kính lớn nhất = số đó; dài và rộng để trống.
  - Thiếu CT: không bịa số.
  - Không rõ: đánh dấu cần xác minh, không đoán.

Ví dụ:
  python3 analysis/scripts/dan_xuat_do_soi_sim.py \\
    --in data/sim/tamsulosin-sim-v1.0.csv \\
    --out data/sim/tamsulosin-sim-v1.1.csv
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_IN = ROOT / "data" / "sim" / "tamsulosin-sim-v1.0.csv"
DEFAULT_OUT = ROOT / "data" / "sim" / "tamsulosin-sim-v1.1.csv"
DEFAULT_DICT = ROOT / "data" / "dictionaries" / "bien-so-tamsulosin.yaml"

AXB_RE = re.compile(
    r"^\s*(\d+(?:[.,]\d+)?)\s*[x×X]\s*(\d+(?:[.,]\d+)?)\s*(?:mm)?\s*$",
    re.IGNORECASE,
)
ONE_RE = re.compile(r"^\s*(\d+(?:[.,]\d+)?)\s*(?:mm)?\s*$", re.IGNORECASE)


def sha256_file(path: Path) -> str:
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


def _num(text: str) -> float:
    return float(text.replace(",", "."))


def _fmt(value: float) -> str:
    text = f"{value:.10f}".rstrip("0").rstrip(".")
    return text


def parse_ct_size(raw: str) -> dict[str, str]:
    """Phân tích kích thước CT nguyên bản. Không đoán khi không rõ."""
    text = (raw or "").strip()
    if not text:
        return {
            "nguyen_ban": "",
            "dai": "",
            "rong": "",
            "max": "",
            "trang_thai": "thieu",
        }
    m_axb = AXB_RE.match(text)
    if m_axb:
        a = _num(m_axb.group(1))
        b = _num(m_axb.group(2))
        dai = max(a, b)
        rong = min(a, b)
        return {
            "nguyen_ban": text,
            "dai": _fmt(dai),
            "rong": _fmt(rong),
            "max": _fmt(dai),
            "trang_thai": "axb",
        }
    m_one = ONE_RE.match(text)
    if m_one:
        n = _num(m_one.group(1))
        return {
            "nguyen_ban": text,
            "dai": "",
            "rong": "",
            "max": _fmt(n),
            "trang_thai": "mot",
        }
    return {
        "nguyen_ban": text,
        "dai": "",
        "rong": "",
        "max": "",
        "trang_thai": "can_xac_minh",
    }


def derive_row(row: dict[str, str]) -> dict[str, str]:
    out = dict(row)
    size0 = (row.get("co_soi_luc_chon_mm") or "").strip()
    parsed0 = parse_ct_size(size0)
    if parsed0["trang_thai"] == "can_xac_minh":
        raise SystemExit(f"{row.get('ma_nc')}: kích thước lúc chọn không rõ, cần xác minh: {size0!r}")
    if parsed0["trang_thai"] != "mot":
        raise SystemExit(
            f"{row.get('ma_nc')}: CSV sim-v1.0 chỉ có một số lúc chọn; không bịa A × B. gặp {parsed0['trang_thai']}"
        )
    # Giữ nguyên chuỗi đã ghi; không đổi 3.0 thành 3.
    out["kich_thuoc_ct_luc_chon_nguyen_ban"] = size0
    out["chieu_dai_soi_luc_chon_mm"] = ""
    out["chieu_rong_soi_luc_chon_mm"] = ""
    out["duong_kinh_lon_nhat_luc_chon_mm"] = size0
    out["co_soi_luc_chon_mm"] = size0

    size1 = (row.get("co_soi_sau_theo_doi_mm") or "").strip()
    if size1:
        parsed1 = parse_ct_size(size1)
        if parsed1["trang_thai"] == "can_xac_minh":
            raise SystemExit(f"{row.get('ma_nc')}: kích thước sau theo dõi không rõ, cần xác minh: {size1!r}")
        if parsed1["trang_thai"] != "mot":
            raise SystemExit(
                f"{row.get('ma_nc')}: CSV sim-v1.0 chỉ có một số sau theo dõi; không bịa A × B."
            )
        out["kich_thuoc_ct_sau_theo_doi_nguyen_ban"] = size1
        out["chieu_dai_soi_sau_theo_doi_mm"] = ""
        out["chieu_rong_soi_sau_theo_doi_mm"] = ""
        out["duong_kinh_lon_nhat_sau_theo_doi_mm"] = size1
        out["co_soi_sau_theo_doi_mm"] = size1
    else:
        out["kich_thuoc_ct_sau_theo_doi_nguyen_ban"] = ""
        out["chieu_dai_soi_sau_theo_doi_mm"] = ""
        out["chieu_rong_soi_sau_theo_doi_mm"] = ""
        out["duong_kinh_lon_nhat_sau_theo_doi_mm"] = ""
        out["co_soi_sau_theo_doi_mm"] = ""
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Dẫn xuất CSV SIM đo sỏi, không bịa A × B")
    ap.add_argument("--in", dest="infile", type=Path, default=DEFAULT_IN)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--dict", dest="dict_path", type=Path, default=DEFAULT_DICT)
    args = ap.parse_args()

    if not args.infile.is_file():
        print(f"Không tìm thấy {args.infile}", file=sys.stderr)
        return 1

    cols = load_columns(args.dict_path)
    with args.infile.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        src_rows = list(reader)

    derived = [derive_row(row) for row in src_rows]
    missing = [c for c in cols if any(c not in row for row in derived)]
    if missing:
        raise SystemExit(f"Cột dẫn xuất thiếu so với dictionary: {missing}")

    n_blank_dai = sum(1 for r in derived if not (r.get("chieu_dai_soi_luc_chon_mm") or "").strip())
    n_blank_rong = sum(1 for r in derived if not (r.get("chieu_rong_soi_luc_chon_mm") or "").strip())
    n_blank_sau_dai = sum(
        1
        for r in derived
        if (r.get("duong_kinh_lon_nhat_sau_theo_doi_mm") or "").strip()
        and not (r.get("chieu_dai_soi_sau_theo_doi_mm") or "").strip()
    )
    n_blank_sau_rong = sum(
        1
        for r in derived
        if (r.get("duong_kinh_lon_nhat_sau_theo_doi_mm") or "").strip()
        and not (r.get("chieu_rong_soi_sau_theo_doi_mm") or "").strip()
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        writer.writeheader()
        for row in derived:
            writer.writerow({c: row.get(c, "") for c in cols})

    print("CẢNH BÁO: dữ liệu mô phỏng — không phải dữ liệu người bệnh thật.")
    print(f"Wrote {args.out} n={len(derived)} từ {args.infile.name}")
    print(f"lúc chọn: chiều dài trống {n_blank_dai}/{len(derived)}; chiều rộng trống {n_blank_rong}/{len(derived)}")
    print(f"sau theo dõi khi có cỡ: chiều dài trống {n_blank_sau_dai}; chiều rộng trống {n_blank_sau_rong}")
    print(f"sha256={sha256_file(args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
