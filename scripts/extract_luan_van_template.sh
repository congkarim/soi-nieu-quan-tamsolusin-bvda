#!/usr/bin/env bash
# Tách template sạch từ repo ví dụ viet-luan-van-AI (không đụng nội dung khoa học repo nguồn).
# CẢNH BÁO: không chạy lại script này trên template hiện tại — DEST bị xóa rồi tạo lại.
# Template OS v2 đã tách sẵn; đề tài mới clone/copy từ template, không extract lại.
# Cách dùng lịch sử (từ thư mục gốc repo ví dụ):
#   ./scripts/extract_luan_van_template.sh
#   DEST=/path/to/luan-van-ai-template ./scripts/extract_luan_van_template.sh
set -euo pipefail

SRC="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${DEST:-$(cd "$SRC/.." && pwd)/luan-van-ai-template}"

echo "SRC=$SRC"
echo "DEST=$DEST"

if [[ -e "$DEST" ]]; then
  echo "DEST đã tồn tại — xóa rồi tạo lại: $DEST"
  rm -rf "$DEST"
fi
mkdir -p "$DEST"

# --- Copy khung (không .git, không output, không data nhạy cảm) ---
rsync -a \
  --exclude '.git/' \
  --exclude 'output/' \
  --exclude '__pycache__/' \
  --exclude '.venv/' \
  --exclude 'venv/' \
  --exclude 'data/raw/***' \
  --exclude 'data/sensitive/***' \
  --exclude 'data/interim/***' \
  --exclude 'data/processed/***' \
  --exclude 'data/sim/***' \
  --exclude 'analysis/outputs/***' \
  --exclude 'analysis/reports/*.json' \
  --exclude 'analysis/reports/p6-*' \
  --exclude 'analysis/reports/wp7-*' \
  --exclude 'analysis/reports/data-sim-*' \
  --exclude 'analysis/reports/p8-*' \
  "$SRC/" "$DEST/"

# Khôi phục README trong bucket dữ liệu
mkdir -p "$DEST/data/raw" "$DEST/data/sensitive" "$DEST/data/interim" \
  "$DEST/data/processed" "$DEST/data/sim" "$DEST/analysis/outputs"
for d in raw sensitive interim processed sim; do
  if [[ -f "$SRC/data/$d/README.md" ]]; then
    cp "$SRC/data/$d/README.md" "$DEST/data/$d/README.md"
  else
    printf '# %s\n\nThư mục giữ chỗ. Nội dung nghiên cứu không commit vào Git.\n' "$d" \
      > "$DEST/data/$d/README.md"
  fi
done
[[ -f "$SRC/analysis/outputs/README.md" ]] && cp "$SRC/analysis/outputs/README.md" "$DEST/analysis/outputs/README.md"

# --- Xóa lớp B: topic-coupled ---
rm -rf "$DEST/docs/protocol"
mkdir -p "$DEST/docs/protocol"
printf '%s\n' '# Protocol' '' 'Thư mục đề cương / phương pháp. Điền từ Phase 1–4 của đề tài mới.' '' \
  > "$DEST/docs/protocol/README.md"

# Quality: chỉ giữ an toàn + báo cáo định dạng khung (nếu có)
find "$DEST/docs/quality" -maxdepth 1 -type f -name '*.md' ! -name 'quy-tac-an-toan-nghien-cuu.md' \
  ! -name 'bao-cao-kiem-tra-dinh-dang.md' -delete 2>/dev/null || true
rm -f "$DEST/docs/requirements/phan-tich-mau-de-cuong-tvb-01.md" 2>/dev/null || true
# README data buckets (không mang DOT/freeze đề tài ví dụ)
printf '%s\n' '# data/' '' 'Bucket dữ liệu nghiên cứu. Raw/sensitive/interim/processed/sim mặc định gitignore (giữ README).' 'Dictionaries và mẫu nhập liệu: điền ở Phase 4 của đề tài mới. Không commit PHI.' '' \
  > "$DEST/data/README.md"
printf '%s\n' '# data/processed' '' 'Dataset phân tích đã ẩn danh (gitignore). Khóa freeze ghi nhận trong docs/protocol khi có.' '' \
  > "$DEST/data/processed/README.md"
printf '%s\n' '# data/interim' '' 'Bản trung gian làm sạch (gitignore). Không commit định danh.' '' \
  > "$DEST/data/interim/README.md"
printf '%s\n' '# analysis/reports' '' 'Báo cáo chạy phân tích / inventory / cross-check của đề tài mới (tạo khi Phase 5–6).' '' \
  > "$DEST/analysis/reports/README.md"

rm -f "$DEST/docs/ethics/"*.pdf 2>/dev/null || true
printf '%s\n' '# Ethics' '' 'Đặt PDF phê duyệt đạo đức của đề tài mới tại đây (không commit nếu chứa thông tin nhạy cảm ngoài phạm vi cho phép).' '' \
  > "$DEST/docs/ethics/README.md"

rm -f "$DEST/templates/branding/"logo-* 2>/dev/null || true
printf '%s\n' '# Branding' '' 'Đặt logo cơ quan của đề tài mới tại đây (ví dụ `logo-co-quan.jpg`).' '' \
  > "$DEST/templates/branding/README.md"

# Data dictionaries / templates TVB
find "$DEST/data/dictionaries" -type f ! -name 'README.md' -delete 2>/dev/null || true
find "$DEST/data/templates" -type f ! -name 'README.md' -delete 2>/dev/null || true
printf '%s\n' '# Data dictionaries' '' 'YAML biến số của đề tài mới (Phase 4 / 13). Hiện trống.' '' \
  > "$DEST/data/dictionaries/README.md"
printf '%s\n' '# Data templates' '' 'Mẫu nhập liệu đề tài mới (ẩn danh). Không commit file có định danh.' '' \
  > "$DEST/data/templates/README.md"
printf '%s\n' '# data/sim' '' 'Dataset mô phỏng (nếu dùng). Mặc định gitignore toàn bộ trừ README.' '' \
  > "$DEST/data/sim/README.md"

# References corpus
: > "$DEST/references/library.bib"
rm -rf "$DEST/references/inbox" "$DEST/references/notes" "$DEST/references/library"
mkdir -p "$DEST/references/inbox" "$DEST/references/notes" "$DEST/references/library"
printf '%s\n' '# Inbox tài liệu' '' 'Đặt PDF/tài liệu chờ đăng ký tại đây (theo quy trình Phase 2).' '' \
  > "$DEST/references/inbox/README.md"
printf '%s\n' '# Notes trích xuất' '' 'Ghi chú trích xuất nguồn đã xác minh.' '' \
  > "$DEST/references/notes/README.md"
for f in source-log.md evidence-matrix.md khoang-trong-nghien-cuu.md chien-luoc-tim-kiem.md; do
  if [[ -f "$DEST/references/$f" ]]; then
    printf '%s\n' "# ${f%.md}" '' 'TODO: Cần người dùng cung cấp / điền ở Phase 2.' '' > "$DEST/references/$f"
  fi
done

# Analysis: bỏ engine gắn đề tài cũ; giữ requirements + check env
rm -rf "$DEST/analysis/pipeline" "$DEST/analysis/app"
mkdir -p "$DEST/analysis/pipeline" "$DEST/analysis/scripts" "$DEST/analysis/reports"
find "$DEST/analysis/scripts" -type f ! -name 'check_environment.py' ! -name 'README.md' -delete 2>/dev/null || true
find "$DEST/analysis/reports" -type f ! -name 'README.md' -delete 2>/dev/null || true
printf '%s\n' '# analysis/pipeline' '' \
  'Engine phân tích metadata-driven viết lại theo biến số đề tài mới (Phase 6+).' \
  'Không mang constants/cột của đề tài ví dụ.' '' \
  > "$DEST/analysis/pipeline/README.md"
printf '%s\n' '# Analysis' '' \
  'Pin: `requirements.txt`. Kiểm tra môi trường: `python3 analysis/scripts/check_environment.py`.' \
  'Pipeline và Streamlit của đề tài ví dụ đã được strip khỏi template.' '' \
  > "$DEST/analysis/README.md"

# Root scripts: chỉ giữ publish + extract + env-related generic
cd "$DEST/scripts"
for f in *; do
  case "$f" in
    build_pre_data.sh|build_reference_docx.py|format_docx.py|fill_list_page_numbers.py|render-luan-van.sh|extract_luan_van_template.sh)
      ;;
    *)
      rm -rf "$f"
      ;;
  esac
done
cd "$SRC"

# Manuscript figures / article body
rm -rf "$DEST/manuscript/figures"
mkdir -p "$DEST/manuscript/figures"
printf '%s\n' '# Figures' '' 'Đặt hình ẩn danh của đề tài mới tại đây. Ghi nguồn trong SOURCES.md.' '' \
  > "$DEST/manuscript/figures/SOURCES.md"

python3 - <<'PY' "$DEST"
from pathlib import Path
import re
import textwrap

dest = Path(__file__) if False else Path(__import__("sys").argv[1])

# --- Stub manuscript ---
# Chương 2: khung cố định + tóm lược vai trò (theo đề tài mẫu; không số liệu)
ch2_body = textwrap.dedent("""\
    # CHƯƠNG 2. ĐỐI TƯỢNG VÀ PHƯƠNG PHÁP NGHIÊN CỨU

    *Vai trò (theo mẫu): khung phương pháp toàn bộ công trình.*

    ## 2.1. Đối tượng nghiên cứu

    *Vai trò (theo mẫu): mở đầu — định nghĩa quần thể (ai, nơi điều trị/can thiệp, khoảng thời gian chọn mẫu); chưa đi sâu tiêu chí.*

    TODO: Cần người dùng cung cấp.

    ### 2.1.1. Tiêu chuẩn lựa chọn

    *Vai trò (theo mẫu): liệt kê điều kiện đưa vào — lâm sàng/cận lâm sàng gợi ý, xác nhận chẩn đoán (tiêu chuẩn vàng của đề tài), yêu cầu hồ sơ đủ phần hành chính–lâm sàng–cận lâm sàng–can thiệp–hậu quả.*

    TODO: Cần người dùng cung cấp.

    ### 2.1.2. Tiêu chuẩn loại trừ

    *Vai trò (theo mẫu): hồ sơ/đối tượng thiếu dữ liệu theo mục tiêu; các loại trừ chuyên môn khác của đề tài.*

    TODO: Cần người dùng cung cấp.

    ## 2.2. Thời gian và địa điểm nghiên cứu

    *Vai trò (theo mẫu): mốc thời gian thu thập và địa điểm (cơ sở) thực hiện.*

    TODO: Cần người dùng cung cấp.

    ## 2.3. Phương pháp nghiên cứu

    *Vai trò (theo mẫu): nhóm các mục thiết kế–cỡ mẫu–các bước (có thể không có prose riêng ngoài heading).*

    ### 2.3.1. Thiết kế nghiên cứu

    *Vai trò (theo mẫu): nêu loại thiết kế (hồi cứu / tiến cứu / cắt ngang / kết hợp); mỗi phần thu thập cái gì, trên nhóm nào; mã bệnh hoặc nguồn chọn nếu có.*

    TODO: Cần người dùng cung cấp.

    ### 2.3.2. Cỡ mẫu và phương pháp chọn mẫu

    *Vai trò (theo mẫu): cách chọn (toàn bộ liên tiếp / xác suất / công thức); cỡ mẫu thực tế từng lớp dữ liệu (nằm viện, tái khám, theo dõi xa); có thể gắn Hình 2.1 sơ đồ nghiên cứu.*

    TODO: Cần người dùng cung cấp.

    ### 2.3.3. Các bước tiến hành nghiên cứu

    *Vai trò (theo mẫu): quy trình vận hành — trích hồ sơ → ghi vào bệnh án nghiên cứu / bước phỏng vấn, v.v.*

    TODO: Cần người dùng cung cấp.

    ## 2.4. Biến số và chỉ số nghiên cứu

    *Vai trò (theo mẫu): khung biến theo mục tiêu; thường trình bày bằng bảng biến (tên biến, định nghĩa, cách đo, phân loại).*

    ### 2.4.1. Đặc điểm lâm sàng, cận lâm sàng

    *Vai trò (theo mẫu): bảng/nhóm biến nền + lâm sàng + cận lâm sàng phục vụ mục tiêu 1.*

    TODO: Cần người dùng cung cấp.

    ### 2.4.2. Đặc điểm can thiệp và kết quả gần

    *Vai trò (theo mẫu): biến trong can thiệp/phẫu thuật và kết cục gần (vd. bảo tồn/cắt, thời gian nằm viện).*

    TODO: Cần người dùng cung cấp.

    ### 2.4.3. Kết quả theo dõi gần

    *Vai trò (theo mẫu): biến tái khám ngắn hạn (lâm sàng, hình ảnh, chỉ số teo/biến chứng…); nêu rõ nhóm áp dụng.*

    TODO: Cần người dùng cung cấp.

    ### 2.4.4. Kết quả theo dõi xa

    *Vai trò (theo mẫu): biến theo dõi dài / khảo sát (chức năng, chất lượng sống, bộ câu hỏi…); nêu rõ nhóm áp dụng.*

    TODO: Cần người dùng cung cấp.

    ### 2.4.5. Các yếu tố liên quan đến kết quả

    *Vai trò (theo mẫu): định nghĩa kết cục chính; liệt kê yếu tố đưa vào phân tích liên quan / mô hình; lưu ý giới hạn diễn giải (quyết định lâm sàng ≠ sinh học thuần).*

    TODO: Cần người dùng cung cấp.

    ## 2.5. Quy trình kỹ thuật / can thiệp nghiên cứu

    *Vai trò (theo mẫu): mô tả chuẩn hóa kỹ thuật đang nghiên cứu — vô cảm, tư thế, đường tiếp cận, các bước, tiêu chí quyết định trong can thiệp, cố định/phòng ngừa, hậu phẫu liên quan kỹ thuật.*

    TODO: Cần người dùng cung cấp.

    ## 2.6. Phương pháp thu thập số liệu

    *Vai trò (theo mẫu): nguồn dữ liệu từng giai đoạn (hồi cứu hồ sơ, tái khám, phỏng vấn…); ai thu thập; ghi vào đâu.*

    TODO: Cần người dùng cung cấp.

    ## 2.7. Công cụ thu thập số liệu

    *Vai trò (theo mẫu): bệnh án nghiên cứu, thang đo/bộ câu hỏi (nguồn, dịch/thẩm định nếu có), trỏ phụ lục mẫu.*

    TODO: Cần người dùng cung cấp.

    ## 2.8. Phương pháp xử lý số liệu

    *Vai trò (theo mẫu): phần mềm; mô tả biến định tính/định lượng; kiểm định so sánh; chiến lược đa biến/ROC nếu có; quy ước thiếu số liệu; ngưỡng p.*

    TODO: Cần người dùng cung cấp.

    ## 2.9. Sai số và cách khống chế sai số

    *Vai trò (theo mẫu): liệt kê loại sai số (thông tin hồi cứu, mất theo dõi, nhớ lại/phỏng vấn, đo lường…) và biện pháp khống chế tương ứng.*

    TODO: Cần người dùng cung cấp.

    ## 2.10. Đạo đức nghiên cứu

    *Vai trò (theo mẫu): không can thiệp điều trị (nếu hồi cứu); đồng ý tham gia phần tiến cứu/phỏng vấn; quyền từ chối; mã hóa/bảo mật; trình bày tổng hợp không định danh; nêu duyệt hội đồng nếu có.*

    TODO: Cần người dùng cung cấp.
""")
chapters = {
    "01-mo-dau.md": "# ĐẶT VẤN ĐỀ\n\nTODO: Cần người dùng cung cấp — đặt vấn đề và mục tiêu nghiên cứu.\n",
    "02-tong-quan.md": "# CHƯƠNG 1. TỔNG QUAN TÀI LIỆU\n\nTODO: Cần người dùng cung cấp — tổng quan tài liệu.\n",
    "03-doi-tuong-phuong-phap.md": ch2_body,
    "04-ket-qua.md": "# CHƯƠNG 3. KẾT QUẢ NGHIÊN CỨU\n\nTODO: Cần người dùng cung cấp — kết quả (không điền số demo).\n",
    "05-ban-luan.md": "# CHƯƠNG 4. BÀN LUẬN\n\nTODO: Cần người dùng cung cấp — bàn luận.\n",
    "06-ket-luan-kien-nghi.md": "# KẾT LUẬN\n\nTODO: Cần người dùng cung cấp.\n\n# KHUYẾN NGHỊ\n\nTODO: Cần người dùng cung cấp.\n",
}
ch_dir = dest / "manuscript" / "chapters"
ch_dir.mkdir(parents=True, exist_ok=True)
for name, body in chapters.items():
    (ch_dir / name).write_text(body, encoding="utf-8")

fm = dest / "manuscript" / "front-matter"
fm.mkdir(parents=True, exist_ok=True)
(fm / "bia.md").write_text(textwrap.dedent("""\
    <!-- Trang bìa — điền cơ quan / đề tài / tác giả của đề tài mới. -->

    TODO: CƠ QUAN CẤP TRÊN

    **TODO: CƠ QUAN THỰC HIỆN**

    **ĐỀ TÀI**

    ### TODO: Cần người dùng cung cấp — TÊN ĐỀ TÀI

    **Chủ nhiệm đề tài:** TODO: Cần người dùng cung cấp

    **Thành viên tham gia:** TODO: Cần người dùng cung cấp

    TODO: ĐỊA DANH - NĂM
"""), encoding="utf-8")
# Đề tài cơ sở (ADR-032): không phụ bìa, không lời cảm ơn, không lời cam đoan
for obsolete in ("phu-bia.md", "loi-cam-on.md", "loi-cam-doan.md"):
    p = fm / obsolete
    if p.exists():
        p.unlink()
(fm / "danh-muc-viet-tat.md").write_text(
    "# DANH MỤC CHỮ VIẾT TẮT\n\n| Viết tắt | Giải nghĩa |\n| --- | --- |\n| TODO | Cần người dùng cung cấp |\n",
    encoding="utf-8",
)
(fm / "danh-muc-bang.md").write_text(
    "# DANH MỤC BẢNG\n\n| Bảng | Trang |\n| --- | --- |\n| Bảng 3.1. TODO: Cần người dùng cung cấp | |\n",
    encoding="utf-8",
)
(fm / "danh-muc-hinh.md").write_text(
    "# DANH MỤC HÌNH ẢNH\n\n| Hình | Trang |\n| --- | --- |\n| Hình 1.1. TODO: Cần người dùng cung cấp | |\n",
    encoding="utf-8",
)
(fm / "danh-muc-bieu-do.md").write_text(
    "# DANH MỤC BIỂU ĐỒ\n\n| Biểu đồ | Trang |\n| --- | --- |\n",
    encoding="utf-8",
)
(fm / "tom-tat-vi.md").write_text("# TÓM TẮT\n\nTODO: Cần người dùng cung cấp — tóm tắt tiếng Việt (dùng cho bài báo).\n", encoding="utf-8")
(fm / "tom-tat-en.md").write_text("# ABSTRACT\n\nTODO: Cần người dùng cung cấp — English abstract.\n", encoding="utf-8")
(fm / "muc-luc.md").write_text("# MỤC LỤC\n\n<!-- Sinh bởi pipeline build; file này chỉ tham chiếu. -->\n", encoding="utf-8")

ap = dest / "manuscript" / "appendices"
ap.mkdir(parents=True, exist_ok=True)
for name, title in [
    ("I-cong-cu-thu-thap.md", "PHỤ LỤC I\n## CÔNG CỤ THU THẬP"),
    ("II-so-do-chon-mau.md", "PHỤ LỤC II\n## SƠ ĐỒ CHỌN MẪU"),
    ("III-bang-bien-so.md", "PHỤ LỤC III\n## BẢNG BIẾN SỐ"),
    ("IV-mau-benh-an-nghien-cuu.md", "PHỤ LỤC IV\n## MẪU BỆNH ÁN NGHIÊN CỨU"),
]:
    (ap / name).write_text(f"# {title}\n\nTODO: Cần người dùng cung cấp.\n", encoding="utf-8")
# Xóa phụ lục/chữ thừa của đề tài cũ
for p in ap.glob("*"):
    if p.name not in {
        "I-cong-cu-thu-thap.md",
        "II-so-do-chon-mau.md",
        "III-bang-bien-so.md",
        "IV-mau-benh-an-nghien-cuu.md",
        "README.md",
    }:
        p.unlink()
(ap / "README.md").write_text("# Phụ lục\n\nBốn phụ lục stub I–IV. Không danh sách BN; không phụ lục đạo đức mặc định.\n", encoding="utf-8")

art = dest / "manuscript" / "article"
art.mkdir(parents=True, exist_ok=True)
(art / "ban-thao.md").write_text("# Bản thảo bài báo\n\nTODO: Cần người dùng cung cấp.\n", encoding="utf-8")
(art / "thong-tin-tac-gia.md").write_text("# Thông tin tác giả bài báo\n\nTODO: Cần người dùng cung cấp.\n", encoding="utf-8")
(art / "README.md").write_text("# Bài báo\n\nSoạn theo thể lệ tạp chí đích của đề tài mới.\n", encoding="utf-8")

(dest / "manuscript" / "main.md").write_text(textwrap.dedent("""\
    # Thứ tự ghép (tham chiếu)

    1. `front-matter/bia.md`
    2. `front-matter/danh-muc-viet-tat.md`
    3. Mục lục (Pandoc `-s --toc` sinh trong build; gắn thêm TLTK + Phụ lục)
    4. `front-matter/danh-muc-bang.md`
    5. `front-matter/danh-muc-hinh.md`
    6. `front-matter/danh-muc-bieu-do.md`
    7. `chapters/01-mo-dau.md` … `06-ket-luan-kien-nghi.md` (Kết luận và Khuyến nghị tách heading)
    8. Tài liệu tham khảo (citeproc)
    9. Phụ lục `I`–`IV` (số La Mã; không danh sách BN; không phụ lục đạo đức mặc định)

    Không ghép: phụ bìa, lời cảm ơn, lời cam đoan (đề tài cơ sở — ADR-032).

    Script: `scripts/build_pre_data.sh`. Tóm tắt VI/EN: chỉ dùng cho `article/`.
"""), encoding="utf-8")
(dest / "manuscript" / "README.md").write_text(
    "# Manuscript\n\nNguồn Markdown luận văn (stub). Điền dần theo phase; không bịa số liệu.\n",
    encoding="utf-8",
)

# --- thong-tin-can-cung-cap blank ---
(dest / "docs" / "requirements" / "thong-tin-can-cung-cap.md").write_text(textwrap.dedent("""\
    # Thông tin cần người dùng cung cấp

    Tài liệu này thuộc Phase 0. Không tự điền thay người dùng.

    Cập nhật lần cuối: `TODO`

    ## Bắt buộc trước Phase 1

    | ID | Thông tin | Trạng thái hiện tại | Ghi chú |
    | --- | --- | --- | --- |
    | R1 | Ý tưởng nghiên cứu ban đầu | TODO: Cần người dùng cung cấp | |
    | R2 | Loại công trình | TODO: Cần người dùng cung cấp | |
    | R3 | Lĩnh vực / chuyên ngành | TODO: Cần người dùng cung cấp | |
    | R4 | Tên dự án chính thức | TODO: Cần người dùng cung cấp | |
    | R4b | Thành viên nhóm nghiên cứu | TODO: Cần người dùng cung cấp | |

    ## Bắt buộc trước thiết kế (Phase 3)

    | ID | Thông tin | Trạng thái hiện tại | Ghi chú |
    | --- | --- | --- | --- |
    | R5 | Đơn vị đào tạo / cơ quan | TODO: Cần người dùng cung cấp | |
    | R6 | Mẫu trình bày luận văn | TODO: Cần người dùng cung cấp | |
    | R7 | Địa điểm–thời gian dự kiến | TODO: Cần người dùng cung cấp | |
    | R8 | Nguồn đối tượng / dữ liệu | TODO: Cần người dùng cung cấp | |
    | R9 | Trạng thái đạo đức nghiên cứu | TODO: Cần người dùng cung cấp | |

    ## Bắt buộc trước phân tích (Phase 5–6)

    | ID | Thông tin | Trạng thái hiện tại | Ghi chú |
    | --- | --- | --- | --- |
    | R10 | Dữ liệu hiện có | TODO: Cần người dùng cung cấp | |
    | R11 | Công cụ thống kê | Python (mặc định ADR-007) | Xác nhận lại nếu khác |
    | R12 | Kế hoạch thống kê / biến số | TODO: Cần người dùng cung cấp | |

    ## Bắt buộc trước xuất bản (Phase 9)

    | ID | Thông tin | Trạng thái hiện tại | Ghi chú |
    | --- | --- | --- | --- |
    | R13 | Quy tắc trích dẫn | TODO: Cần người dùng cung cấp | |
    | R14 | Thành phần nộp | TODO: Cần người dùng cung cấp | |
    | R15 | Font, lề, cấu trúc | Theo BSNT nếu dùng mẫu kèm template | |
    | R16 | Tạp chí / thể lệ bài báo | TODO: Cần người dùng cung cấp | |
    | R17 | Logo cơ quan | TODO: Cần người dùng cung cấp | |
"""), encoding="utf-8")

# --- .gitignore: bỏ allowlist TVB / data_sim ---
gi = dest / ".gitignore"
text = gi.read_text(encoding="utf-8")
text = re.sub(r"^!data/templates/.*\n", "", text, flags=re.M)
text = re.sub(r"^!data/sim/.*\n", "", text, flags=re.M)
text = re.sub(r"^!references/notes/_pubmed.*\n", "", text, flags=re.M)
gi.write_text(text, encoding="utf-8")

# --- Safety doc generalize ---
safety = dest / "docs" / "quality" / "quy-tac-an-toan-nghien-cuu.md"
safety.write_text(textwrap.dedent("""\
    # Quy tắc an toàn nghiên cứu

    Áp dụng cho dự án luận văn / đề tài nghiên cứu y khoa dùng khung AI Project OS.  
    Bổ sung chi tiết cho ADR-002 / ADR-005 và `AGENTS.md`.  
    Không thay thế quy định pháp lý / đạo đức của cơ quan thực hiện.

    ## 1. Nguyên tắc cốt lõi

    1. **Không bịa** số liệu, kết quả, p-value, bảng thống kê, tài liệu tham khảo, DOI/PMID, kết luận.
    2. **Dữ liệu gốc bất biến**: không sửa file raw tại chỗ; mọi làm sạch tạo bản dẫn xuất + nhật ký.
    3. **Không commit định danh** người bệnh vào Git.
    4. **Không tải** dữ liệu nghiên cứu lên dịch vụ bên ngoài nếu chưa được chủ nhiệm đề tài cho phép rõ.
    5. Thông tin thiếu đánh dấu `TODO: Cần người dùng cung cấp` hoặc `CHƯA XÁC MINH`.

    ## 2. Phân loại dữ liệu

    | Loại | Ví dụ | Được phép trong Git? |
    | --- | --- | --- |
    | Raw / có định danh | Export HIS, Excel có họ tên/ngày sinh đầy đủ/SĐT/địa chỉ/số hồ sơ gốc, ảnh có khuôn mặt, DICOM | **Không** (`data/raw/`, `data/sensitive/`) |
    | Interim đang làm sạch | Bản trung gian còn mã định danh nội bộ dễ truy vết ra cá nhân | **Không** (mặc định ignore) |
    | Processed đã ẩn danh | Dataset phân tích chỉ còn mã nghiên cứu | Chỉ khi task cho phép và đã kiểm tra |
    | Dictionary / codebook | Tên biến, mã hóa, không có dòng bệnh nhân | Có |
    | Kết quả tổng hợp | Bảng n, %, không ô có n quá nhỏ dễ nhận dạng | Có khi đã QC |
    | Phụ lục danh sách BN | Không họ tên đầy đủ; mã hồ sơ; có xác nhận cơ sở | Chỉ bản đã ẩn danh |

    ## 3. Quy tắc ẩn danh tối thiểu

    Loại hoặc mã hóa: họ tên; ngày sinh đầy đủ; địa chỉ chi tiết, SĐT, CCCD; số hồ sơ gốc → mã nghiên cứu; ảnh nhận dạng / DICOM.

    File mapping mã nghiên cứu ↔ mã hồ sơ gốc: lưu ngoài Git.

    ## 4. Lưu trữ và sao lưu

    - Raw: chỉ trên môi trường được cơ quan/chủ nhiệm cho phép.
    - Sao lưu raw không đẩy lên Git remote công khai.

    ## 5. Checklist trước mỗi commit liên quan dữ liệu / phụ lục

    - [ ] Không có họ tên, SĐT, địa chỉ, ngày sinh đầy đủ của BN trong diff.
    - [ ] Không stage `data/raw/`, `data/sensitive/`, file dữ liệu chưa được duyệt.
    - [ ] Không dùng `git add .`.
    - [ ] Phụ lục danh sách BN (nếu có) đã bỏ họ tên đầy đủ.
    - [ ] Không có ảnh khuôn mặt / DICOM trong commit.

    ## 6. Vai trò

    | Vai trò | Trách nhiệm an toàn dữ liệu |
    | --- | --- |
    | Chủ nhiệm đề tài | Quyết định cho phép dùng/chia sẻ dữ liệu; xác nhận bản ẩn danh |
    | Thành viên nhóm | Tuân thủ ẩn danh; không tự chia sẻ raw ra ngoài |
    | Coding agent | Không bịa số liệu; không commit định danh; báo cáo nếu phát hiện PII trong diff |

    ## 7. Liên quan file repo

    - `.gitignore`: chặn raw và định dạng dữ liệu thường gặp.
    - `docs/ethics/`: PDF phê duyệt của đề tài (khi có).
    - Mẫu trình bày: tuân thủ quy định phụ lục danh sách BN của đơn vị.
"""), encoding="utf-8")

print("Stubs + safety + gitignore OK")
PY

# --- Extract framework ADRs ---
python3 - <<'PY' "$SRC/.ai/decisions.md" "$DEST/.ai/decisions.md"
from pathlib import Path
import sys
src, dest = Path(sys.argv[1]), Path(sys.argv[2])
text = src.read_text(encoding="utf-8")
keep_ids = {
    "ADR-000", "ADR-001", "ADR-002", "ADR-003", "ADR-004", "ADR-005",
    "ADR-006", "ADR-007", "ADR-008", "ADR-009", "ADR-010",
    "ADR-019", "ADR-020",
}
# Split by ## ADR-
parts = text.split("\n## ")
header = parts[0].rstrip() + "\n"
blocks = []
for p in parts[1:]:
    title_line = p.split("\n", 1)[0]
    aid = title_line.split(" ", 1)[0]
    if aid in keep_ids:
        body = p
        # Soft-generalize ADR-005 title context in first line only if needed
        blocks.append("## " + body.rstrip() + "\n")
# Order: 001..010, 019, 020, 000 last
order = [f"ADR-{i:03d}" for i in range(1, 11)] + ["ADR-019", "ADR-020", "ADR-000"]
by_id = {}
for b in blocks:
    aid = b.split(" ", 1)[1].split(" ", 1)[0] if b.startswith("## ") else ""
    # "## ADR-001 — ..."
    first = b.splitlines()[0]
    aid = first.replace("## ", "").split(" ", 1)[0]
    by_id[aid] = b
out = [header, ""]
for aid in order:
    if aid in by_id:
        out.append(by_id[aid])
        out.append("")
dest.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
print(f"ADRs kept: {sorted(by_id)}")
PY

# --- Reset .ai state to Phase 0 ---
cat > "$DEST/.ai/context.md" <<'EOF'
# Bối cảnh dự án

## Tên dự án

TODO: Cần người dùng cung cấp — tên đề tài / tên thư mục repository.

## Mục đích

Quản lý toàn bộ quá trình xây dựng công trình nghiên cứu / luận văn theo AI Project OS `v1.0.0`, từ ý tưởng đến xuất DOCX/PDF sẵn sàng in.

## Vấn đề cần giải quyết

Thiếu khung làm việc có kiểm soát để agent và người dùng theo dõi bối cảnh, roadmap, task và nguồn nội dung nghiên cứu mà không bịa số liệu, không lẫn dữ liệu nhạy cảm vào Git.

## Người sử dụng

- Nghiên cứu viên / học viên thực hiện đề tài.
- Coding agent (Cursor/Codex).
- Người hướng dẫn: `TODO: Cần người dùng cung cấp` nếu có.

## Phạm vi

- Workflow nghiên cứu theo phase/task AI Project OS.
- Một nguồn nội dung: Markdown + BibTeX + script phân tích Python.
- Pipeline xuất bản: Markdown → Pandoc → DOCX; PDF qua LibreOffice khi cần.

## Ngoài phạm vi

- Tự tạo số liệu / tài liệu tham khảo / kết luận giả.
- Tư vấn điều trị thay người có thẩm quyền.
- Tự nộp công trình hộ người dùng.

## Nguyên tắc thiết kế

- AI Project OS là nguồn quy ước vận hành.
- Không bịa nội dung nghiên cứu; đánh dấu phần chưa biết.
- Dữ liệu gốc bất biến; không commit định danh.
- Chỉ làm đúng task hiện tại.

## Công nghệ hoặc định dạng sử dụng

- AI Project OS `v1.0.0`.
- Phân tích: Python (ADR-007); không dùng SPSS mặc định.
- Pipeline: ADR-006 / ADR-009 / ADR-010.
- Mẫu hình thức mặc định kèm template: BSNT (`templates/Quy-dinh-LV-BSNT.pdf`) — xác nhận lại nếu đơn vị khác.

## Thông tin nghiên cứu hiện có

Xem `docs/requirements/thong-tin-can-cung-cap.md`. Mọi ô bắt buộc còn `TODO` cho đến khi người dùng cung cấp.

## Các lệnh thường dùng

```sh
git status --short
./scripts/render-luan-van.sh --pre-data --pdf
MAKE_PDF=1 PROFILE=PRE_DATA ./scripts/build_pre_data.sh
```

## Ràng buộc

- Không commit secret, raw có định danh, `.env`.
- Không bịa metadata khoa học.
- Chi tiết: `docs/quality/quy-tac-an-toan-nghien-cuu.md`.
EOF

cat > "$DEST/.ai/task.md" <<'EOF'
# Task hiện tại

## ID

`P0-T1`

## Phase

Phase 0 — Khởi tạo và xác lập bối cảnh

## Trạng thái

`DOING`

## Mục tiêu

Xác nhận template đã sẵn sàng; thu thập thông tin đề tài mới vào `start.md` / `thong-tin-can-cung-cap.md` và đồng bộ `.ai/context.md`.

## Việc tiếp theo

- `P0-T2` — Thu thập và xác nhận thông tin dự án còn thiếu
- Không nhảy Phase 1 khi còn ô bắt buộc trống
EOF

cat > "$DEST/.ai/task-checklist.md" <<'EOF'
# Checklist Phase 0 — P0-T1

- [ ] Đã clone/copy từ template sạch (không copy repo ví dụ đầy đủ)
- [ ] Đã điền hoặc đánh dấu TODO trong `start.md` / `thong-tin-can-cung-cap.md`
- [ ] `.ai/context.md` phản ánh đúng thông tin đã có / chưa có
- [ ] Smoke build PRE_DATA stub thành công
- [ ] Grep không còn dấu vết đề tài ví dụ (thoát vị / Đông Anh / data_sim / …)
EOF

cat > "$DEST/.ai/plan.md" <<'EOF'
# Plan — P0-T1

1. Điền thông tin đề tài mới (người dùng).
2. Đồng bộ context / form thu thập.
3. Smoke-test pipeline PRE_DATA.
4. Chuyển P0-T2 khi đủ thông tin bắt buộc trước Phase 1.
EOF

cat > "$DEST/.ai/roadmap.md" <<'EOF'
# Roadmap

## Mục tiêu tổng thể

Xây dựng và hoàn thiện luận văn / đề tài nghiên cứu theo quy trình kiểm soát AI Project OS, xuất PDF/DOCX sẵn sàng nộp.

## Chú giải trạng thái

- `TODO` / `PLANNING` / `DOING` / `VERIFYING` / `DONE` / `HANDOFF` / `BLOCKED` / `WAITING`

### PRE_DATA / FINAL (ADR-009)

- **PRE_DATA:** bản in thử đủ hình thức; ô số liệu trống; không dùng số demo.
- **FINAL_REAL_DATA:** bản nộp sau dữ liệu thật + cross-check PASS.

## Trạng thái hiện tại

- Phase: **0** — Khởi tạo
- Task: **P0-T1**
- Đây là **template sạch** — chưa gắn đề tài cụ thể.

## Bảng các phase

| Phase | Tên | Trạng thái |
| --- | --- | --- |
| Phase 0 | Khởi tạo và xác lập bối cảnh | `DOING` |
| Phase 1 | Xác lập vấn đề nghiên cứu | `TODO` |
| Phase 2 | Khảo sát bằng chứng và khoảng trống | `TODO` |
| Phase 3 | Đề cương và phương pháp | `TODO` |
| Phase 4 | Công cụ và quản trị dữ liệu | `TODO` |
| Phase 5 | Thu thập, làm sạch và khóa dữ liệu | `TODO` |
| Phase 6 | Phân tích thống kê | `TODO` |
| Phase 7 | Viết luận văn và bài báo | `TODO` |
| Phase 8 | Kiểm tra chất lượng | `TODO` |
| Phase 9 | Định dạng và xuất bản | `TODO` |
| Phase 10 | Bảo vệ / lưu trữ | `TODO` |

## Task Phase 0

| ID | Task | Trạng thái |
| --- | --- | --- |
| P0-T1 | Khởi tạo từ template / xác nhận khung | `DOING` |
| P0-T2 | Thu thập và xác nhận thông tin dự án | `TODO` |
| P0-T3 | Quy tắc an toàn và `.gitignore` | `TODO` |
| P0-T4 | Chốt pipeline làm việc | `TODO` |
| P0-T5 | Cấu trúc thư mục tối thiểu | `TODO` |
EOF

# README + start.md cho template
cat > "$DEST/README.md" <<'EOF'
# Template luận văn — AI Project OS

Template sạch để khởi tạo **đề tài mới**. Không chứa số liệu / bản thảo của đề tài ví dụ.

## Bắt đầu

1. Clone hoặc copy thư mục này thành repo riêng.
2. Điền `start.md` và `docs/requirements/thong-tin-can-cung-cap.md`.
3. Đọc `AGENTS.md` → `.ai/context.md` → task hiện tại.
4. Xem `docs/requirements/huong-dan-clone-de-tai-moi.md`.
5. Smoke-test: `./scripts/render-luan-van.sh --pre-data --pdf`

## Nguồn

Tách từ khung đã chín của dự án ví dụ (pipeline BSNT + skills ADR-019/020). Lịch sử Git bắt đầu lại từ commit template.
EOF

# Soft-reset start.md section 2 placeholders (keep bootstrap prompt)
python3 - <<'PY' "$DEST/start.md"
from pathlib import Path
import sys
p = Path(sys.argv[1])
text = p.read_text(encoding="utf-8")
# Ensure placeholders remain; no topic-specific paste expected in template start.md
if "DÁN Ý TƯỞNG" not in text and "[DÁN Ý TƯỞNG" not in text:
    pass
p.write_text(text, encoding="utf-8")
print("start.md kept")
PY

# Re-link skills (rsync may have copied symlinks; verify)
ln -sfn ../../medical-thesis-review-skill/medical-thesis-review \
  "$DEST/.cursor/skills/medical-thesis-review"
ln -sfn ../../bo-cuc-luan-van-skill/bo-cuc-luan-van \
  "$DEST/.cursor/skills/bo-cuc-luan-van"
mkdir -p "$DEST/.agents/skills"
ln -sfn ../../medical-thesis-review-skill/medical-thesis-review \
  "$DEST/.agents/skills/medical-thesis-review"
ln -sfn ../../bo-cuc-luan-van-skill/bo-cuc-luan-van \
  "$DEST/.agents/skills/bo-cuc-luan-van"

# Copy guide if missing (should already be rsynced from SRC after we wrote it)
if [[ ! -f "$DEST/docs/requirements/huong-dan-clone-de-tai-moi.md" ]]; then
  cp "$SRC/docs/requirements/huong-dan-clone-de-tai-moi.md" \
    "$DEST/docs/requirements/huong-dan-clone-de-tai-moi.md"
fi

# AGENTS.md: soften current-phase lines if any — keep as-is (generic enough via skills section)
# Fix README status — already overwritten

echo "=== Grep topic leftovers (expect few/none in content) ==="
rg -n 'Đông Anh|TVB|thoát vị|Nguyễn Chúc|DOT-2026|data_sim|455-QD|38 BN|FREEZE-2026' \
  "$DEST" --glob '!.git/**' --glob '!**/huong-dan-clone-de-tai-moi.md' \
  --glob '!**/extract_luan_van_template.sh' \
  --glob '!medical-thesis-review-skill/**' \
  --glob '!bo-cuc-luan-van-skill/**' \
  --glob '!.cursor/skills/van-phong-hoc-thuat/**' \
  || true

echo "=== git init + commit ==="
cd "$DEST"
git init -b main
git add -A
# Stage carefully without secrets — no .env expected
git status --short | head -80
git commit -m "$(cat <<'EOF'
[P0-T1] Khởi tạo template luận văn AI Project OS

Tách khung OS + pipeline PDF + skills từ repo ví dụ; stub manuscript;
reset Phase 0; không mang data_sim / protocol / bản thảo đề tài cũ.
EOF
)"

echo "DONE template at $DEST"
