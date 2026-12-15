#!/usr/bin/env bash
# Build bản luận văn (DOCX; PDF tùy chọn).
# ADR-006 / ADR-009 / ADR-010 / ADR-028–030 (OS v2).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# Chuẩn hóa profile: SIM|REAL (+ alias PRE_DATA|FINAL_REAL_DATA)
PROFILE_RAW="${PROFILE:-SIM}"
case "$PROFILE_RAW" in
  PRE_DATA|SIM) PROFILE="SIM"; PANODOC_PROFILE="PRE_DATA" ;;
  FINAL_REAL_DATA|REAL) PROFILE="REAL"; PANODOC_PROFILE="FINAL_REAL_DATA" ;;
  *)
    echo "PROFILE không hợp lệ: $PROFILE_RAW (dùng SIM|REAL|PRE_DATA|FINAL_REAL_DATA)" >&2
    exit 2
    ;;
esac

OUT_DIR="${OUT_DIR:-$ROOT/output}"
STAMP="$(date +%Y%m%d)"
DOCX="$OUT_DIR/luan-van-${PROFILE}-${STAMP}.docx"
PDF="$OUT_DIR/luan-van-${PROFILE}-${STAMP}.pdf"
COMBINED="$OUT_DIR/_combined_pre_data.md"
TOC_MD="$OUT_DIR/_toc_pre_data.md"
MAKE_PDF="${MAKE_PDF:-0}"
SKIP_FORMAT="${SKIP_FORMAT:-0}"
SKIP_STATE_CHECK="${SKIP_STATE_CHECK:-0}"
REFERENCE_DOC="${REFERENCE_DOC:-$ROOT/templates/reference-luan-van.docx}"
FORMAT_CFG="${FORMAT_CFG:-$ROOT/templates/format-luan-van.yaml}"

mkdir -p "$OUT_DIR"

# Đồng bộ manuscript_binding.profile trước gate
if command -v python3 >/dev/null; then
  python3 - <<PY
from pathlib import Path
import yaml
p = Path(".ai/state.yaml")
if p.is_file():
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    mb = data.setdefault("manuscript_binding", {})
    mb["profile"] = "$PROFILE"
    p.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
PY
fi

if [[ "$SKIP_STATE_CHECK" != "1" ]]; then
  echo "Gate: check_state.py --strict-build…"
  python3 "$ROOT/scripts/check_state.py" --strict-build
  echo "Gate: stamp_provenance.py --check…"
  python3 "$ROOT/scripts/stamp_provenance.py" --check
fi

if [[ ! -f "$REFERENCE_DOC" ]] || [[ "${REBUILD_REFERENCE:-0}" == "1" ]]; then
  python3 "$ROOT/scripts/build_reference_docx.py"
fi

# Thứ tự front matter đề tài cơ sở (ADR-032): bìa → danh mục viết tắt
# (không phụ bìa, không lời cảm ơn, không lời cam đoan)
FRONT=(
  manuscript/front-matter/bia.md
  manuscript/front-matter/danh-muc-viet-tat.md
)

# Mục lục: Đặt vấn đề → Kết luận/Khuyến nghị; sau đó gắn thêm TLTK + Phụ lục
TOC_SOURCES=(
  manuscript/chapters/01-mo-dau.md
  manuscript/chapters/02-tong-quan.md
  manuscript/chapters/03-doi-tuong-phuong-phap.md
  manuscript/chapters/04-ket-qua.md
  manuscript/chapters/05-ban-luan.md
  manuscript/chapters/06-ket-luan-kien-nghi.md
)

# Thân sau mục lục: danh mục bảng/hình/biểu đồ → chương → TLTK → phụ lục
# Tóm tắt VI/EN: không ghép vào bản đóng quyển; dùng cho bài báo.
BODY_BEFORE_REFS=(
  manuscript/front-matter/danh-muc-bang.md
  manuscript/front-matter/danh-muc-hinh.md
  manuscript/front-matter/danh-muc-bieu-do.md
  manuscript/chapters/01-mo-dau.md
  manuscript/chapters/02-tong-quan.md
  manuscript/chapters/03-doi-tuong-phuong-phap.md
  manuscript/chapters/04-ket-qua.md
  manuscript/chapters/05-ban-luan.md
  manuscript/chapters/06-ket-luan-kien-nghi.md
)
APPENDICES=(
  manuscript/appendices/I-cong-cu-thu-thap.md
  manuscript/appendices/II-so-do-chon-mau.md
  manuscript/appendices/III-bang-bien-so.md
  manuscript/appendices/IV-mau-benh-an-nghien-cuu.md
)
BODY=(
  "${BODY_BEFORE_REFS[@]}"
  "${APPENDICES[@]}"
)

# Trang danh mục bảng/hình/biểu đồ: bỏ qua nếu không có mục thật (tránh trang trống)
is_empty_object_list() {
  local f="$1"
  case "$f" in
    *danh-muc-bang.md|*danh-muc-hinh.md|*danh-muc-bieu-do.md) ;;
    *) return 1 ;;
  esac
  [[ -f "$f" ]] || return 0
  # Có ít nhất một dòng mục: | Bảng 3.1. … | hoặc | Hình 1.1. …
  if grep -E '^\|[[:space:]]*(Bảng|Hình|Biểu đồ)[[:space:]]+[0-9]' "$f" >/dev/null; then
    return 1
  fi
  return 0
}

# Sinh mục lục bằng Pandoc (--toc) từ các nguồn heading
{
  for f in "${TOC_SOURCES[@]}"; do
    [[ -f "$f" ]] || continue
    printf '\n\n'
    cat "$f"
  done
} > "$OUT_DIR/_toc_src.md"

pandoc "$OUT_DIR/_toc_src.md" \
  -s \
  --toc \
  --toc-depth=3 \
  -t markdown \
  -o "$TOC_MD.tmp"

python3 - <<'PY' "$TOC_MD.tmp" "$TOC_MD"
import re
import sys
from pathlib import Path
src, dest = Path(sys.argv[1]), Path(sys.argv[2])
text = src.read_text(encoding="utf-8")
lines = text.splitlines()
out = ["# MỤC LỤC", ""]
# Với -s --toc, các dòng TOC nằm trước heading nội dung đầu tiên dạng "# ..."
for line in lines:
    if line.startswith("# ") and "MỤC LỤC" not in line.upper():
        break
    # bỏ attribute {#toc-...}
    line = re.sub(r"\{#toc-[^}]+\}", "", line)
    if line.startswith("-") or line.startswith(" ") or line.strip() == "":
        out.append(line.rstrip())
# Đề tài cơ sở: mục lục có TLTK và Phụ lục (không điền số trang in)
out.append("- [TÀI LIỆU THAM KHẢO](#)")
out.append("- [PHỤ LỤC](#)")
dest.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
print(f"TOC lines={sum(1 for x in out if x.startswith('-'))} → {dest}")
PY
rm -f "$TOC_MD.tmp"

{
  cat <<'YAML'
---
lang: vi-VN
suppress-bibliography: false
reference-section-title: ""
---

YAML
  for f in "${FRONT[@]}"; do
    if [[ ! -f "$f" ]]; then
      echo "ERROR: thiếu file $f" >&2
      exit 2
    fi
    printf '\n\n'
    cat "$f"
    printf '\n\n'
  done
  printf '\n\n'
  cat "$TOC_MD"
  printf '\n\n'
  for f in "${BODY_BEFORE_REFS[@]}"; do
    if [[ ! -f "$f" ]]; then
      echo "ERROR: thiếu file $f" >&2
      exit 2
    fi
    if is_empty_object_list "$f"; then
      echo "Skip (danh mục không có nội dung): $f" >&2
      continue
    fi
    printf '\n\n'
    cat "$f"
    printf '\n\n'
  done
  # TLTK trước phụ lục (quy định BSNT); citeproc đổ vào div #refs
  printf '\n\n# TÀI LIỆU THAM KHẢO\n\n::: {#refs}\n:::\n\n'
  for f in "${APPENDICES[@]}"; do
    if [[ ! -f "$f" ]]; then
      echo "ERROR: thiếu file $f" >&2
      exit 2
    fi
    printf '\n\n'
    cat "$f"
    printf '\n\n'
  done
} > "$COMBINED"

echo "Combined → $COMBINED"

# Inject token bảng/giá trị từ results bundle (ADR-030)
echo "Inject results tokens…"
python3 "$ROOT/scripts/inject_results.py" "$COMBINED" -o "$COMBINED" --allow-empty

# Gate: danh mục bắt buộc khi có trong bản ghép (biểu đồ chỉ khi có mục thật)
REQUIRED_LIST_HEADINGS=(
  "DANH MỤC CHỮ VIẾT TẮT"
  "DANH MỤC BẢNG"
  "DANH MỤC HÌNH ẢNH"
)
for heading in "${REQUIRED_LIST_HEADINGS[@]}"; do
  if ! grep -Fq "# $heading" "$COMBINED"; then
    echo "ERROR: thiếu heading bắt buộc trong combined: # $heading" >&2
    exit 2
  fi
done
# BIỂU ĐỒ: nếu file có mục thật thì phải có trong combined
if ! is_empty_object_list "manuscript/front-matter/danh-muc-bieu-do.md"; then
  if ! grep -Fq "# DANH MỤC BIỂU ĐỒ" "$COMBINED"; then
    echo "ERROR: thiếu DANH MỤC BIỂU ĐỒ dù file có mục thật" >&2
    exit 2
  fi
fi

echo "Building DOCX ($PROFILE)…"

pandoc "$COMBINED" \
  -o "$DOCX" \
  --from markdown \
  --to docx \
  --citeproc \
  --bibliography=references/library.bib \
  --csl=references/csl/vancouver.csl \
  --reference-doc="$REFERENCE_DOC" \
  --resource-path=manuscript:manuscript/figures:templates/branding:references \
  --toc=false \
  -V profile="$PANODOC_PROFILE"

echo "Wrote (raw Pandoc): $DOCX"

if [[ "$SKIP_FORMAT" != "1" ]]; then
  echo "Post-process format (ADR-010)…"
  python3 "$ROOT/scripts/format_docx.py" "$DOCX" -o "$DOCX" -c "$FORMAT_CFG"
fi

echo "Wrote: $DOCX"

if [[ "$MAKE_PDF" == "1" ]]; then
  echo "Converting PDF via LibreOffice…"
  soffice --headless --convert-to pdf --outdir "$OUT_DIR" "$DOCX"
  BASE="$(basename "$DOCX" .docx).pdf"
  if [[ -f "$OUT_DIR/$BASE" && "$OUT_DIR/$BASE" != "$PDF" ]]; then
    mv -f "$OUT_DIR/$BASE" "$PDF"
  fi
  echo "Wrote: $PDF"

  # Điền số trang in vào danh mục bảng/hình, rồi convert PDF lần 2
  echo "Fill list-of-tables/figures page numbers from PDF…"
  python3 "$ROOT/scripts/fill_list_page_numbers.py" "$DOCX" "$PDF"
  echo "Re-converting PDF after page-number fill…"
  soffice --headless --convert-to pdf --outdir "$OUT_DIR" "$DOCX"
  if [[ -f "$OUT_DIR/$BASE" && "$OUT_DIR/$BASE" != "$PDF" ]]; then
    mv -f "$OUT_DIR/$BASE" "$PDF"
  fi
  echo "Wrote: $PDF"
fi

if grep -q 'DEMO_PLACEHOLDER_NOT_RESEARCH' "$COMBINED"; then
  echo "WARNING: combined chứa chuỗi DEMO — kiểm tra lại nguồn manuscript." >&2
fi

if [[ "$PROFILE" == "REAL" || "$PROFILE" == "FINAL_REAL_DATA" ]]; then
  if grep -n '\*\*……\*\*' \
    manuscript/chapters/04-ket-qua.md \
    manuscript/chapters/05-ban-luan.md \
    manuscript/chapters/06-ket-luan-kien-nghi.md; then
    echo "ERROR: REAL còn ô kết quả **……** trong Chương 3–Kết luận." >&2
    exit 2
  fi
  if grep -E '\{\{(TABLE|VALUE):' "$COMBINED"; then
    echo "ERROR: REAL còn token chưa inject trong combined." >&2
    exit 2
  fi
fi

echo "DONE profile=$PROFILE"
