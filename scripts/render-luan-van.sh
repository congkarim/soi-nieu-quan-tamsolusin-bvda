#!/usr/bin/env bash
# Render luận văn DOCX / PDF từ Markdown (wrapper quanh build_pre_data.sh).
#
# Cách dùng (từ thư mục gốc repo):
#   ./scripts/render-luan-van.sh              # DOCX FINAL (mặc định)
#   ./scripts/render-luan-van.sh --pdf        # DOCX + PDF FINAL
#   ./scripts/render-luan-van.sh --docx       # chỉ DOCX FINAL (tường minh)
#   ./scripts/render-luan-van.sh --pre-data   # DOCX PRE_DATA
#   ./scripts/render-luan-van.sh --pre-data --pdf
#
# Biến môi trường vẫn được truyền tiếp (OUT_DIR, SKIP_FORMAT, …).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

usage() {
  cat <<'EOF'
Render luận văn (Markdown → Pandoc → DOCX; PDF qua LibreOffice khi --pdf).

  ./scripts/render-luan-van.sh              # DOCX FINAL_REAL_DATA
  ./scripts/render-luan-van.sh --pdf        # DOCX + PDF FINAL
  ./scripts/render-luan-van.sh --docx       # chỉ DOCX FINAL
  ./scripts/render-luan-van.sh --pre-data   # DOCX PRE_DATA
  ./scripts/render-luan-van.sh --pre-data --pdf

Đầu ra: output/luan-van-<PROFILE>-YYYYMMDD.docx[.pdf]
EOF
}

PROFILE="FINAL_REAL_DATA"
MAKE_PDF=0

for arg in "$@"; do
  case "$arg" in
    --pdf|pdf)
      MAKE_PDF=1
      ;;
    --docx|docx)
      MAKE_PDF=0
      ;;
    --pre-data|--pre|pre-data)
      PROFILE="PRE_DATA"
      ;;
    --final|final)
      PROFILE="FINAL_REAL_DATA"
      ;;
    -h|--help|help)
      usage
      exit 0
      ;;
    *)
      echo "Tham số không hợp lệ: $arg" >&2
      usage >&2
      exit 1
      ;;
  esac
done

export PROFILE MAKE_PDF
exec "$ROOT/scripts/build_pre_data.sh"
