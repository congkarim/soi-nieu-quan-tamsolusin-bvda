# Front matter và số trang (v1.1)

Quy ước đã chốt trên đề tài mẫu (P9-T2.1, 2026-08-15). Khi áp dụng đề tài khác: đối chiếu YAML/ADR repo trước; Bước 0 dò pipeline.

## Bìa

- Lề khung bìa **riêng** (khác lề thân BSNT), ví dụ T/B/L/R ≈ 2 / 2 / 2,5 / 2 cm + `inner_pad_cm`.
- Khung: **hai** hình VML trong header (ngoài đậm, trong mỏng) — tránh `pgBorders` với LibreOffice.
- Logo: bản crop cover; đoạn ảnh dùng style **không** `firstLine` (LV_Body có thụt 1 cm → logo lệch phải dù `jc=center`).
- Khối chủ nhiệm / thành viên: **2 dòng** căn giữa khung (nhãn đậm + tên thường), cách tiêu đề đề tài một khoảng (`author_space_before_cm`).

## Cảm ơn / cam đoan

- Khối chữ ký: bảng (hoặc khối) rộng ≥ ~1/3 khổ chữ (nới nếu dòng ngày dài), **căn phải trang**, chữ **căn giữa** trong khối.
- Dòng ngày dạng: `Hà Nội, ngày …… tháng …… năm YYYY`.

## Danh mục bảng / hình / biểu đồ

- Markdown nguồn: bảng **2 cột** (tên đầy đủ | số trang), không hàng tiêu đề nhìn thấy.
- Post-process: không viền; cột 1 `jc=both`; cột 2 hẹp (~1,8 cm), `jc=center`.
- **Bỏ trang** nếu không có mục thật (vd. không có biểu đồ) — đừng in trang placeholder.
- Số trang danh mục: điền lúc build từ PDF (không hard-code lâu dài trong MD nếu pipeline hỗ trợ fill).

## Mục lục

- `TOC_SOURCES` chỉ: Đặt vấn đề → các chương → Kết luận / kiến nghị.
- **Không** đưa danh mục VT/bảng/hình/biểu đồ, TLTK, phụ lục vào mục lục.
- Mỗi dòng mục lục phải có số trang (leader chấm + số), khớp trang in.

## Số trang in trên trang

| Phạm vi | Số trang |
| --- | --- |
| Bìa, phụ bìa, cảm ơn, cam đoan, mục lục, danh mục | Không |
| Đặt vấn đề → hết Kết luận / kiến nghị | Ả Rập, bắt đầu 1 |
| TLTK, phụ lục | Không |

- Vị trí (override đề tài này so với BSNT “giữa trên”): **góc dưới bên phải** (`page_number.position: bottom_right`).
- Công thức điền số vào mục lục / danh mục:

```text
printed = (pdf_index_của_heading_hoặc_caption - pdf_index_ĐẶT_VẤN_ĐỀ) + 1
```

Không đọc chữ số ở đầu trang khi số đã chuyển xuống footer.

## Pipeline build (khi có PDF)

```text
Pandoc → format_docx.py → LibreOffice PDF
       → fill_list_page_numbers.py (DOCX)
       → LibreOffice PDF lần 2
```

## An toàn ghép Markdown

Mọi `echo` log bên trong khối `{ ... } > "$COMBINED"` **phải** dùng `>&2`.  
Nếu không, chuỗi kiểu `Skip (danh mục…)` sẽ lọt vào DOCX/PDF.

Script dự án tham chiếu (không copy vào skill): `scripts/build_pre_data.sh`, `scripts/format_docx.py`, `scripts/fill_list_page_numbers.py`, `templates/format-luan-van.yaml`.
