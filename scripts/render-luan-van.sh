#!/usr/bin/env bash
# Render luận văn DOCX / PDF từ Markdown (wrapper quanh build_pre_data.sh).
#
# Cách dùng (từ thư mục gốc repo):
#   ./scripts/render-luan-van.sh --sim --pdf     # khuyến nghị bản xem SIM
#   ./scripts/render-luan-van.sh --real --pdf    # bản data thật (Phase F)
#   ./scripts/render-luan-van.sh --pre-data      # alias → SIM (tương thích ngược)
#   ./scripts/render-luan-van.sh --final         # alias → REAL
#
# Biến môi trường vẫn được truyền tiếp (OUT_DIR, SKIP_FORMAT, …).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

usage() {
  cat <<'EOF'
Render luận văn (Markdown → Pandoc → DOCX; PDF qua LibreOffice khi --pdf).

  ./scripts/render-luan-van.sh --sim [--pdf]
  ./scripts/render-luan-van.sh --real [--pdf]
  ./scripts/render-luan-van.sh --pre-data [--pdf]   # alias SIM
  ./scripts/render-luan-van.sh --final [--pdf]      # alias REAL

Đầu ra: output/luan-van-<PROFILE>-YYYYMMDD.docx[.pdf]
PROFILE nội bộ: SIM | REAL (alias PRE_DATA | FINAL_REAL_DATA vẫn chấp nhận trong build).
EOF
}

PROFILE="SIM"
MAKE_PDF=0

for arg in "$@"; do
  case "$arg" in
    --pdf|pdf)
      MAKE_PDF=1
      ;;
    --docx|docx)
      MAKE_PDF=0
      ;;
    --sim|sim)
      PROFILE="SIM"
      ;;
    --real|real)
      PROFILE="REAL"
      ;;
    --pre-data|--pre|pre-data)
      PROFILE="SIM"
      ;;
    --final|final)
      PROFILE="REAL"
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
