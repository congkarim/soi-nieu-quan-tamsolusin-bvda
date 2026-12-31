# bo-cuc-luan-van skill

**Phiên bản:** `v1.3` (ADR-032 đề tài cơ sở — không phụ bìa/cảm ơn/cam đoan; Kết luận + Khuyến nghị tách; mục lục có TLTK + Phụ lục; 2026-12-15)

Skill dùng chung cho Cursor và Codex: chỉnh **bố cục / dàn trang / trình bày** bản in luận văn (PDF chuẩn in), không sửa nội dung khoa học.

## Mục tiêu

- Sửa bố cục theo từng khối lớn (bìa → phụ lục) đến khi đủ in đóng quyển.
- Chỉ đụng lớp layout (Markdown cấu trúc, thứ tự build, `reference.docx`, YAML + post-process DOCX).
- Tái sử dụng được cho đề tài khác nhờ Bước 0 — dò pipeline dự án.
- Luôn PLAN-FIRST trước khi sửa.

## Cài cho Codex / Cursor

Một nguồn trong repo; symlink tương đối (ADR-020):

```text
bo-cuc-luan-van-skill/bo-cuc-luan-van/   # nguồn
.agents/skills/bo-cuc-luan-van -> ../../bo-cuc-luan-van-skill/bo-cuc-luan-van
.cursor/skills/bo-cuc-luan-van -> ../../bo-cuc-luan-van-skill/bo-cuc-luan-van
```

Thêm nội dung `AGENTS.snippet.md` vào `AGENTS.md` của repo (không ghi đè quy tắc hiện có).

## Cách gọi

```text
Sửa bố cục trang bìa theo skill bo-cuc-luan-van. Chỉ layout; không đổi số liệu.
```

```text
Rà soát PDF bản in FINAL: mục lục, số trang, bảng Chương 3. Plan trước rồi sửa từng task.
```

## Không dùng skill này khi

- Cần sửa số liệu, citation, diễn giải khoa học → `medical-thesis-review`.
- Cần viết/biên tập câu chữ học thuật → `van-phong-hoc-thuat`.
- Định dạng bài báo tạp chí (ngoài phạm vi cho đến khi mở rộng skill).

## Tài liệu

- `v1.1` — `references/front-matter-va-so-trang.md` (bìa, chữ ký, danh mục, số trang).
- `v1.2` — `references/bang-nghien-cuu-va-muc-luc.md` (bảng nghiên cứu, mục lục, CHƯƠNG 5).
- `v1.3` — ADR-032 đề tài cơ sở: không phụ bìa/cảm ơn/cam đoan; Kết luận + Khuyến nghị tách; mục lục có TLTK + Phụ lục.
