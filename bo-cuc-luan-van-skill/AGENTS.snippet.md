# Bố cục luận văn — quy tắc agent

Khi nhiệm vụ liên quan đến chỉnh sửa bố cục, dàn trang, trình bày bản in PDF/DOCX của **luận văn** (không phải nội dung khoa học), hãy sử dụng skill `bo-cuc-luan-van` (**v1.2**).

Nguồn skill (một lõi, không sửa `SKILL.md` khi cài): `bo-cuc-luan-van-skill/bo-cuc-luan-van/`.
Gắn tool (symlink, ADR-020):

- Codex: `.agents/skills/bo-cuc-luan-van/`
- Cursor: `.cursor/skills/bo-cuc-luan-van/`

## Quy tắc bắt buộc

1. **PLAN-FIRST:** trước mọi thay đổi layout, trình bày plan: phạm vi khối, lớp sửa (1–4), điểm lệch quy định, cách kiểm tra sau build.
2. Sau plan, nếu đủ thông tin thì thực hiện ngay; không hỏi xác nhận hình thức.
3. **Layout-only:** không sửa số liệu, citation, kết luận, tên bảng/hình, dữ liệu nghiên cứu.
4. Sửa đúng một trong bốn lớp: Markdown cấu trúc → build/ghép → `reference.docx` → YAML/`format_docx.py`.
5. Mỗi task nhỏ: build → soi PDF → sửa → rebuild → gate layout-only → cập nhật checklist.
6. Bám quy định trình bày đã chốt trong repo (ví dụ BSNT thích ứng); chỗ lệch thì sửa và báo từng điểm. **Số trang:** theo `page_number.position` trong YAML dự án (đề tài này: dưới-phải — có thể khác BSNT “giữa trên”).
7. Phạm vi mặc định: **chỉ luận văn**; bài báo để sau.
8. Front matter / mục lục / danh mục: `references/front-matter-va-so-trang.md` (v1.3, ADR-032). Bảng nghiên cứu / mục lục / Kết luận–Khuyến nghị: `references/bang-nghien-cuu-va-muc-luc.md` (v1.3).
