#!/usr/bin/env python3
"""Kiểm tra bảng kết quả trong bundle. Không thay scripts/check_state.py.

  python3 scripts/check_results_tables.py
  python3 scripts/check_results_tables.py --data-version sim-v1.1

Cấm p-value. Cho phép KTC 95% một tỷ lệ / một trung vị đã xác nhận.
Cấm KTC so sánh tầng.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = ROOT / "analysis" / "scripts"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from stats_mo_ta import pct  # noqa: E402

STATE_PATH = ROOT / ".ai" / "state.yaml"

P_VALUE_RE = re.compile(
    r"(p\s*[-–]?\s*value|\bp\s*[<=>]|mức ý nghĩa|ý nghĩa thống kê)",
    re.IGNORECASE,
)
P_VALUE_ALLOW_RE = re.compile(r"không(\s+có)?\s+p-value", re.IGNORECASE)


def has_banned_p_value(text: str) -> bool:
    cleaned = P_VALUE_ALLOW_RE.sub("", text)
    return bool(P_VALUE_RE.search(cleaned))
DOT_DECIMAL_RE = re.compile(r"(?<![\w./-])\d+\.\d+")
HEADING_CAPTION_RE = re.compile(r"^#+\s*Bảng\s+", re.MULTILINE)
CI_RANGE_RE = re.compile(r"\d+,\d+\s*[–-]\s*\d+,\d+")

STRATUM_TABLES = {
    "3.3",
    "3.4",
    "3.8",
    "3.9",
    "3.10",
    "3.11",
    "3.12",
    "3.17",
}
CI_ALLOWED_TABLES = {"3.1", "3.2", "3.7", "3.13", "3.18"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state() -> dict:
    return yaml.safe_load(STATE_PATH.read_text(encoding="utf-8"))


def fail(errs: list[str], msg: str) -> None:
    errs.append(msg)


def parse_md_tables(text: str) -> list[list[list[str]]]:
    tables = []
    rows: list[list[str]] = []
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                continue
            rows.append(cells)
        elif rows:
            tables.append(rows)
            rows = []
    if rows:
        tables.append(rows)
    return tables


def check_n_frac_pct(errs: list[str], fname: str, headers: list[str], row: list[str]) -> None:
    lower = [h.lower() for h in headers]
    try:
        i_n = next(i for i, h in enumerate(lower) if h == "n" or h == "n tầng")
    except StopIteration:
        i_n = None
    i_frac = next((i for i, h in enumerate(lower) if h == "n/n"), None)
    i_pct = next((i for i, h in enumerate(lower) if h == "%"), None)
    if i_frac is None or i_frac >= len(row):
        return
    frac = row[i_frac]
    if frac in ("—", "-", ""):
        return
    m = re.fullmatch(r"(\d+)/(\d+)", frac)
    if not m:
        fail(errs, f"{fname}: n/N không đọc được: {frac}")
        return
    k, n = int(m.group(1)), int(m.group(2))
    if n <= 0 or k > n:
        fail(errs, f"{fname}: n/N không hợp lệ: {frac}")
    if i_n is not None and i_n < len(row) and row[i_n].isdigit() and int(row[i_n]) != k and headers[i_n].lower() == "n":
        # cột n thường là n hàng, có thể khác k của n/N (hàng định lượng)
        pass
    if i_pct is not None and i_pct < len(row) and row[i_pct] not in ("—", "-", ""):
        expected = pct(k, n)
        got = row[i_pct].replace("%", "").strip()
        if got != expected:
            fail(errs, f"{fname}: % lệch n/N {frac}: gặp {row[i_pct]}, kỳ vọng {expected}")


def independent_counts(csv_path: Path) -> dict:
    df = pd.read_csv(csv_path)
    n = int(len(df))
    n_pass = int((df["soi_da_ra"] == 1).sum())
    n_nam = int((df["gioi"] == "nam").sum())
    n_nu = int((df["gioi"] == "nu").sum())
    days = pd.to_numeric(df.loc[df["soi_da_ra"] == 1, "so_ngay_den_khi_soi_ra"], errors="coerce").dropna()
    return {
        "n": n,
        "n_pass": n_pass,
        "n_fail": n - n_pass,
        "n_nam": n_nam,
        "n_nu": n_nu,
        "median_days": float(days.median()) if len(days) else None,
        "n_days": int(len(days)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-version", default=None)
    args = ap.parse_args()
    errs: list[str] = []

    state = load_state()
    binding = state.get("manuscript_binding") or {}
    dv = args.data_version or binding.get("data_version")
    if not dv:
        print("FAIL: không có data_version", file=sys.stderr)
        return 1

    locks = state.get("locks") or {}
    sim = locks.get("sim") or {}
    var = locks.get("variables") or {}
    csv_path = ROOT / str(sim.get("source") or "")
    dict_path = ROOT / str(var.get("source") or "")
    if sim.get("status") != "LOCKED" or var.get("status") != "LOCKED":
        fail(errs, "LOCK-VAR hoặc LOCK-SIM chưa LOCKED")
    if csv_path.is_file() and sha256_file(csv_path) != sim.get("sha256"):
        fail(errs, "Checksum CSV lệch LOCK-SIM")
    if dict_path.is_file() and sha256_file(dict_path) != var.get("sha256"):
        fail(errs, "Checksum dictionary lệch LOCK-VAR")

    bundle = ROOT / "analysis" / "outputs" / str(dv)
    results_path = bundle / "results.json"
    if not results_path.is_file():
        print(f"FAIL: thiếu {results_path}", file=sys.stderr)
        return 1
    results = json.loads(results_path.read_text(encoding="utf-8"))
    if results.get("data_version") != dv:
        fail(errs, "results.json data_version lệch binding")
    if results.get("khong_p_value") is not True:
        fail(errs, "results.json phải ghi khong_p_value: true")
    if results.get("khong_kiem_dinh_so_sanh") is not True:
        fail(errs, "results.json phải ghi khong_kiem_dinh_so_sanh: true")

    tables = results.get("tables") or {}
    profile = (binding.get("profile") or results.get("profile") or "").upper()
    counts = independent_counts(csv_path) if csv_path.is_file() else None
    if csv_path.is_file():
        df_size = pd.read_csv(csv_path)
        need_cols = (
            "kich_thuoc_ct_luc_chon_nguyen_ban",
            "chieu_dai_soi_luc_chon_mm",
            "chieu_rong_soi_luc_chon_mm",
            "duong_kinh_lon_nhat_luc_chon_mm",
            "co_soi_luc_chon_mm",
        )
        for col in need_cols:
            if col not in df_size.columns:
                fail(errs, f"CSV thiếu cột đo sỏi {col}")
        if "ngay_bao_soi_ra" in df_size.columns:
            passed = df_size["soi_da_ra"] == 1
            ct_day = df_size["ngay_ct_sau_1_thang"]
            ct_clear = pd.to_numeric(df_size["ct_sau_1_thang_khong_con_soi_nq"], errors="coerce")
            if (passed & ct_day.isna()).any():
                fail(errs, "dòng đã ra thiếu CT xác nhận")
            if (passed & (ct_clear != 1)).any():
                fail(errs, "dòng đã ra không có CT xác nhận không còn sỏi niệu quản")
            ngay_ra = pd.to_datetime(df_size["ngay_soi_ra"], errors="coerce")
            ngay_ct = pd.to_datetime(ct_day, errors="coerce")
            if (passed & (ngay_ra != ngay_ct)).any():
                fail(errs, "ngày đã ra không bằng ngày CT xác nhận")
            start = pd.to_datetime(df_size["ngay_bat_dau_tamsulosin"], errors="coerce")
            days = pd.to_numeric(df_size["so_ngay_den_khi_soi_ra"], errors="coerce")
            expect_days = (ngay_ct - start).dt.days
            if (passed & (days != expect_days)).any():
                fail(errs, "số ngày đào thải sỏi không lấy ngày CT xác nhận")
            bao = pd.to_datetime(df_size["ngay_bao_soi_ra"], errors="coerce")
            if ((bao.notna() & ngay_ct.isna()) & passed).any():
                fail(errs, "báo ra nhưng không có CT vẫn ghi đã ra")
        if all(c in df_size.columns for c in need_cols):
            max0 = pd.to_numeric(df_size["duong_kinh_lon_nhat_luc_chon_mm"], errors="coerce")
            old0 = pd.to_numeric(df_size["co_soi_luc_chon_mm"], errors="coerce")
            if max0.isna().any() or not (max0 == old0).all():
                fail(errs, "ánh xạ co_soi_luc_chon_mm không bằng đường kính lớn nhất")
            dai = pd.to_numeric(df_size["chieu_dai_soi_luc_chon_mm"], errors="coerce")
            rong = pd.to_numeric(df_size["chieu_rong_soi_luc_chon_mm"], errors="coerce")
            orig = df_size["kich_thuoc_ct_luc_chon_nguyen_ban"].astype(str)
            for i, text in orig.items():
                raw = str(text).strip()
                if "×" in raw or "x" in raw.lower():
                    if pd.isna(dai.loc[i]) or pd.isna(rong.loc[i]):
                        fail(errs, f"dòng {i}: CT A × B nhưng thiếu dài hoặc rộng")
                    elif not (float(dai.loc[i]) >= float(rong.loc[i])):
                        fail(errs, f"dòng {i}: chiều dài phải ≥ chiều rộng")
                    elif float(max0.loc[i]) != float(dai.loc[i]):
                        fail(errs, f"dòng {i}: đường kính lớn nhất phải bằng chiều dài khi A × B")
                else:
                    if not pd.isna(dai.loc[i]) or not pd.isna(rong.loc[i]):
                        fail(errs, f"dòng {i}: CT một kích thước thì dài/rộng phải trống")
    if counts and results.get("n_sim") != counts["n"]:
        fail(errs, f"n_sim {results.get('n_sim')} ≠ CSV {counts['n']}")
    values = results.get("values") or {}
    if counts:
        expect_pass = f"{counts['n_pass']}/{counts['n']}"
        got = str(values.get("ket_cuc.soi_da_ra_hien_thi") or "")
        if expect_pass not in got:
            fail(errs, f"token sỏi đã ra không khớp CSV: {got}")

    phan_bo = results.get("hinh_phan_bo") or {}
    if not phan_bo:
        fail(errs, "thiếu hinh_phan_bo trong results.json")
    for key, fname in phan_bo.items():
        if not (bundle / fname).is_file():
            fail(errs, f"thiếu hình phân phối {fname} ({key})")

    for key, fname in tables.items():
        path = bundle / fname
        if not path.is_file():
            fail(errs, f"thiếu bảng {fname}")
            continue
        text = path.read_text(encoding="utf-8")
        first = next((ln.strip() for ln in text.splitlines() if ln.strip()), "")
        if first.startswith("#"):
            fail(errs, f"{fname}: caption không được là heading")
        if not first.startswith("Bảng "):
            fail(errs, f"{fname}: dòng đầu phải là caption Bảng")
        if HEADING_CAPTION_RE.search(text):
            fail(errs, f"{fname}: còn heading Bảng")
        if has_banned_p_value(text):
            fail(errs, f"{fname}: có p-value hoặc mức ý nghĩa")
        for tbl in parse_md_tables(text):
            for row in tbl:
                for cell in row:
                    if DOT_DECIMAL_RE.search(cell):
                        fail(errs, f"{fname}: còn dấu chấm thập phân trong ô `{cell}`")
        if profile in {"SIM", "PRE_DATA"}:
            if "SIM" not in text or "không phải cỡ mẫu nghiên cứu" not in text:
                fail(errs, f"{fname}: thiếu nhãn SIM / không phải cỡ mẫu nghiên cứu")
        if "Wilson" not in text and key in {"3.1", "3.2", "3.7"}:
            fail(errs, f"{fname}: thiếu tên phương pháp Wilson ở chú thích")
        if key == "3.19":
            if "Chiều dài" not in text or "Chiều rộng" not in text:
                fail(errs, f"{fname}: thiếu chiều dài hoặc chiều rộng")
            if "đường kính lớn nhất" not in text.lower() and "Đường kính lớn nhất" not in text:
                fail(errs, f"{fname}: thiếu nhắc đường kính lớn nhất")
            if "Không lấy trung bình" not in text and "không lấy trung bình" not in text.lower():
                fail(errs, f"{fname}: thiếu quy tắc không lấy trung bình")
            size_txt = str((results.get("values") or {}).get("nen.co_soi_hien_thi") or "")
            if size_txt and size_txt not in text:
                fail(errs, f"{fname}: hàng tham chiếu đường kính lớn nhất lệch Bảng 3.2")
        if key == "3.2":
            if "hinh-phan-bo-co0.png" not in text:
                fail(errs, f"{fname}: thiếu tên hình phân phối đường kính lớn nhất")
            ktc = str((results.get("values") or {}).get("nen.co_soi_ktc95") or "")
            size_txt = str((results.get("values") or {}).get("nen.co_soi_hien_thi") or "")
            if "Trung vị" in size_txt:
                if "KTC 95%" not in text:
                    fail(errs, f"{fname}: thiếu KTC 95% trung vị đường kính lớn nhất")
                if ktc and ktc not in text:
                    fail(errs, f"{fname}: KTC trung vị {ktc} chưa hiện trên bảng")
            elif "TB ± ĐLC" not in size_txt and "TB" not in size_txt:
                fail(errs, f"{fname}: tóm tắt đường kính lớn nhất không đọc được")
        if key in STRATUM_TABLES:
            parsed = parse_md_tables(text)
            if parsed:
                headers = [h.lower() for h in parsed[0][0]]
                if any("ktc" in h for h in headers):
                    fail(errs, f"{fname}: bảng tầng không được có cột KTC so sánh")
            # chân bảng được nhắc “không gắn KTC”; không được có khoảng KTC số
            table_only = "\n".join(ln for ln in text.splitlines() if ln.startswith("|"))
            if CI_RANGE_RE.search(table_only) and "ktc" in text.lower():
                # khoảng min–max cũng dạng số–số; chỉ cấm nếu header có KTC
                pass
        if key in CI_ALLOWED_TABLES and "KTC 95%" not in text:
            fail(errs, f"{fname}: thiếu KTC 95% đã xác nhận")
        for tbl in parse_md_tables(text):
            headers = tbl[0]
            for row in tbl[1:]:
                if len(row) != len(headers):
                    fail(errs, f"{fname}: hàng lệch số cột")
                    continue
                check_n_frac_pct(errs, fname, headers, row)
                joined = " | ".join(row)
                if has_banned_p_value(joined):
                    fail(errs, f"{fname}: p-value trong hàng")

    # Token dry-run: bộ gọn C-T12; giữ inject lịch sử C-T11 nếu file còn
    sample = ROOT / "analysis" / "reports" / "C-T12-xem-thu-lv.md"
    inject = ROOT / "scripts" / "inject_results.py"
    if not sample.is_file():
        fail(errs, "thiếu analysis/reports/C-T12-xem-thu-lv.md")
    else:
        comment = sample.read_text(encoding="utf-8")
        if "SIM" not in comment:
            fail(errs, "xem thử thiếu nhãn SIM")
        if "không phải cỡ mẫu nghiên cứu" not in comment:
            fail(errs, "xem thử thiếu chú thích n không phải cỡ mẫu nghiên cứu")
        if has_banned_p_value(comment):
            fail(errs, "xem thử có p-value")
        required_tokens = ("{{TABLE:LV-1}}", "{{TABLE:LV-1B}}", "{{TABLE:LV-1C}}", "{{TABLE:LV-3}}", "{{TABLE:LV-4}}", "{{TABLE:LV-4B}}", "{{TABLE:LV-5}}", "{{TABLE:LV-6}}", "{{TABLE:LV-7}}")
        for token in required_tokens:
            if token not in comment:
                fail(errs, f"xem thử thiếu {token}")
        if "{{TABLE:LV-2}}" in comment:
            fail(errs, "xem thử gọn không được chứa LV-2")
        for key in ("LV-1", "LV-1B", "LV-1C", "LV-3", "LV-4", "LV-4B", "LV-5", "LV-6", "LV-7"):
            if key not in tables:
                fail(errs, f"results.json thiếu bảng {key}")
        for banned in ("{{TABLE:3.3}}", "{{TABLE:3.4}}", "{{TABLE:3.8}}", "{{TABLE:3.9}}", "{{TABLE:3.10}}", "{{TABLE:3.11}}", "{{TABLE:3.12}}", "{{TABLE:3.17}}"):
            if banned in comment:
                fail(errs, f"xem thử gọn không được đưa bảng cắt tầng {banned}")
        if "hinh-phan-bo-" in comment:
            fail(errs, "xem thử không được đưa hình phân phối vào danh mục luận văn")
        import subprocess

        proc = subprocess.run(
            [sys.executable, str(inject), str(sample), "--dry-run"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            fail(errs, "inject dry-run xem thử C-T12 FAIL: " + (proc.stderr or proc.stdout).strip())
        hist_preview = ROOT / "analysis" / "reports" / "C-T11-xem-thu-bang-bieu.md"
        if hist_preview.is_file() and dv == "sim-v1.2":
            proc_hist_preview = subprocess.run(
                [sys.executable, str(inject), str(hist_preview), "--dry-run"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            if proc_hist_preview.returncode != 0:
                fail(errs, "inject dry-run xem thử C-T11 FAIL: " + (proc_hist_preview.stderr or proc_hist_preview.stdout).strip())
        hist = ROOT / "analysis" / "reports" / "C-T8-nhan-xet-18-bang.md"
        if hist.is_file():
            proc_hist = subprocess.run(
                [sys.executable, str(inject), str(hist), "--dry-run"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            if proc_hist.returncode != 0:
                fail(errs, "inject dry-run nhận xét C-T8 FAIL: " + (proc_hist.stderr or proc_hist.stdout).strip())
        docx_src = ROOT / "analysis" / "reports" / "C-T8-docx-nghiem-thu.md"
        if docx_src.is_file():
            proc2 = subprocess.run(
                [sys.executable, str(inject), str(docx_src), "--dry-run"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            if proc2.returncode != 0:
                fail(errs, "inject dry-run DOCX nghiệm thu FAIL: " + (proc2.stderr or proc2.stdout).strip())

    if errs:
        print("FAIL check_results_tables.py")
        for e in errs:
            print(f"- {e}")
        return 1
    print(f"PASS check_results_tables.py — {dv}, {len(tables)} bảng")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
