---
name: bo-cuc-luan-van
description: "Dùng khi người dùng yêu cầu chỉnh bố cục, dàn trang, trình bày bản in luận văn (PDF/DOCX): bìa, phụ bìa, mục lục, số trang, hình, bảng, TLTK, phụ lục. Skill bắt buộc PLAN-FIRST; chỉ sửa layout (Markdown cấu trúc, build script, reference.docx, YAML/post-process); không sửa số liệu hay nội dung khoa học. Áp dụng cho Cursor và Codex."
---

# Bố cục luận văn — bản in PDF

**Phiên bản skill:** `v1.2` (bảng nghiên cứu + mục lục không bullet + CHƯƠNG 5 KL/KN — P9-T2.1).

## 1. Mục tiêu

Chỉnh **hình thức in đóng quyển** của luận văn sao cho khớp quy định trình bày đã chốt trong repo, với PDF xuất ra là chuẩn bản in.

Không thay thế:

- `medical-thesis-review` (nội dung / khoa học / phản biện);
- `van-phong-hoc-thuat` (câu chữ học thuật).

Phạm vi mặc định: **luận văn**. Bài báo tạp chí: ngoài phạm vi trừ khi người dùng mở rộng rõ ràng.

## 2. Quy tắc bất biến: PLAN-FIRST

Trước mọi sửa layout, trình bày plan tối thiểu (xem `templates/layout-task-plan.md`):

- Khối đang sửa (bìa, mục lục, Chương 3, …).
- Điểm lệch so với quy định / PDF hiện tại.
- **Lớp sửa** dự kiến (1–4).
- File sẽ đụng tới.
- Cách kiểm tra: build + `inspect_pdf_layout.py` + `check_layout_only.py`.
- Ràng buộc khóa: số liệu, citation, tên bảng/hình.

Sau plan: nếu đủ dữ liệu thì **làm ngay**, không hỏi xác nhận hình thức.

## 3. Bước 0 — Dò pipeline dự án (bắt buộc khi áp dụng đề tài khác)

Không hard-code tên file. Tìm trong repo:

| Vai trò | Gợi ý tìm |
| --- | --- |
| Quy định trình bày | `templates/*quy*dinh*.pdf`, `docs/requirements/tom-tat-quy-dinh*.md`, ADR mẫu LV |
| Build script | `scripts/build*.sh`, Makefile target xuất luận văn |
| Config định dạng | `templates/format*.yaml` / `*.yml` |
| Reference DOCX | `templates/reference*.docx` |
| Post-process | `scripts/format_docx.py` hoặc tương đương |
| Fill số trang | `scripts/fill_list_page_numbers.py` (nếu có) |
| Nguồn Markdown | `manuscript/` (front-matter, chapters, appendices) |
| Bản in gần nhất | `output/*.pdf` |

Ghi kết quả dò vào plan trước khi sửa.

## 4. Bốn lớp sửa (chọn đúng một lớp chính mỗi lần)

1. **Markdown cấu trúc** — heading, thứ tự đoạn trong một file phần, caption, ảnh.
2. **Build / ghép** — thứ tự file trong script Pandoc, `--citeproc`, vị trí refs, TOC.
3. **`reference.docx` / style `LV_*`** — font, cỡ, giãn dòng, style heading/body/caption.
4. **YAML + post-process** — lề, khung bìa, section break, số trang, page break major, bảng `cantSplit`.

Chi tiết: `references/kien-truc-pipeline-layout.md`.

## 5. Layout-only — không được đụng

- Số liệu, `n`, `%`, CI, p-value, inventory khóa.
- Citation / BibTeX / nội dung TLTK (chỉ được **di chuyển vị trí khối** và style).
- Kết luận khoa học, prose substantive.
- `data/`, `analysis/` (trừ khi task riêng yêu cầu regenerate hình từ pipeline đã khóa).

Gate: `scripts/check_layout_only.py` so sánh text chuẩn hóa PDF trước/sau.

## 6. Thứ tự khối khuyến nghị

1. Trang bìa  
2. Phụ bìa  
3. Lời cảm ơn → Lời cam đoan (đúng quy định; khối chữ ký phải)  
4. Mục lục (**chỉ** Đặt vấn đề → Kết luận/kiến nghị; **có số trang**; **không bullet**)  
5. Danh mục (viết tắt; bảng/hình nếu có mục — **bỏ trang trống**)  
6. Đặt vấn đề + hệ thống số trang (Ả Rập từ đây; vị trí theo YAML đã chốt)  
7. Chương 1–2 (hình, heading)  
8. Chương 3 (bảng nghiên cứu)  
9. Chương 4 + **CHƯƠNG 5** Kết luận / kiến nghị (có số chương)  
10. Tài liệu tham khảo (trước phụ lục nếu quy định yêu cầu; **không số trang**)  
11. Phụ lục (**không số trang**)  
12. Tóm tắt VI/EN (nếu thuộc bản đóng quyển)  
13. Rà soát cuối + checklist  

Catalog lỗi: `references/loi-bo-cuc-thuong-gap.md`.  
Quy ước front matter / số trang (v1.1): `references/front-matter-va-so-trang.md`.  
Quy ước bảng / mục lục / CHƯƠNG 5 (v1.2): `references/bang-nghien-cuu-va-muc-luc.md`.

## 6b. Front matter & số trang (v1.1)

Tóm tắt — chi tiết trong `references/front-matter-va-so-trang.md`:

- Bìa: khung VML nét đôi; logo không firstLine; CN/TV 2 dòng căn giữa.
- Cảm ơn/cam đoan: chữ ký căn phải ~1/3 khung.
- Danh mục bảng/hình: 2 cột, col1 căn đều; điền số bằng offset từ Đặt vấn đề.
- Số trang in: thường `bottom_right`; thân Đặt vấn đề → trước TLTK; không số front/TOC/danh mục/TLTK/phụ lục.
- Build: PDF → fill số → PDF lần 2; log Skip chỉ `>&2`.

## 6c. Bảng nghiên cứu & mục lục (v1.2)

Tóm tắt — chi tiết trong `references/bang-nghien-cuu-va-muc-luc.md`:

- Bảng: full khung chữ; cột số hẹp cố định căn giữa; cột chữ giãn; `vMerge` cột 1; caption+ghi chú `keepNext` tới bảng; khoảng sau bảng.
- Mục lục: strip bullet Word (`numPr`); thụt lề theo cấp; leader + số trang.
- KL/KN: `# CHƯƠNG 5. …` + `5.1` / `5.2` (đồng bộ pattern chương).

## 7. Quy trình một task nhỏ

1. Đọc quy định + dò pipeline (Bước 0).  
2. Plan (PLAN-FIRST).  
3. Soi PDF hiện tại (`inspect_pdf_layout.py`).  
4. Sửa đúng lớp.  
5. Rebuild DOCX + PDF.  
6. Soi lại trang liên quan; chạy `check_layout_only.py`.  
7. Cập nhật checklist / task OS nếu repo dùng AI Project OS.  
8. Commit theo quy ước repo (chỉ file thuộc phạm vi).

## 8. Definition of Done (một khối)

- [ ] Plan đã trình bày trước khi sửa.
- [ ] PDF khối đó khớp quy định (hoặc đã báo điểm lệch còn lại).
- [ ] Không đổi số liệu / citation / prose khoa học ngoài ý muốn.
- [ ] Gate layout-only PASS (hoặc giải thích chênh lệch do di chuyển khối cố ý).
- [ ] Checklist task cập nhật.

## 9. Tài liệu kèm

- `references/quy-dinh-trinh-bay.md`
- `references/kien-truc-pipeline-layout.md`
- `references/loi-bo-cuc-thuong-gap.md`
- `references/front-matter-va-so-trang.md`
- `references/bang-nghien-cuu-va-muc-luc.md`
- `templates/layout-task-plan.md`
- `templates/layout-checklist.md`
- `scripts/inspect_pdf_layout.py`
- `scripts/check_layout_only.py`
