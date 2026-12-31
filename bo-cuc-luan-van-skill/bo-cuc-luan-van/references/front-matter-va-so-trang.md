# Front matter và số trang (v1.3)

Quy ước đề tài cơ sở (ADR-032). Khi áp dụng đề tài khác: đối chiếu YAML/ADR repo trước; Bước 0 dò pipeline.

## Bìa

- Lề khung bìa **riêng** (khác lề thân BSNT), ví dụ T/B/L/R ≈ 2 / 2 / 2,5 / 2 cm + `inner_pad_cm`.
- Khung: **hai** hình VML trong header (ngoài đậm, trong mỏng) — tránh `pgBorders` với LibreOffice.
- Logo: bản crop cover; đoạn ảnh dùng style **không** `firstLine` (LV_Body có thụt 1 cm → logo lệch phải dù `jc=center`).
- Khối chủ nhiệm / thành viên: **2 dòng** căn giữa khung (nhãn đậm + tên thường), cách tiêu đề đề tài một khoảng (`author_space_before_cm`).
- `cover.end_marker`: **`DANH MỤC CHỮ VIẾT TẮT`** (không còn phụ bìa).

## Không dùng mặc định

- Phụ bìa
- Lời cảm ơn
- Lời cam đoan

## Danh mục bảng / hình / biểu đồ

- Markdown nguồn: bảng **2 cột** (tên đầy đủ | số trang), không hàng tiêu đề nhìn thấy.
- Post-process: không viền; cột 1 `jc=both`; cột 2 hẹp (~1,8 cm), `jc=center`.
- **Bỏ trang** nếu không có mục thật (vd. không có biểu đồ) — đừng in trang placeholder.
- Số trang danh mục: điền lúc build từ PDF (không hard-code lâu dài trong MD nếu pipeline hỗ trợ fill).

## Mục lục

- `TOC_SOURCES`: Đặt vấn đề → các chương → Kết luận / Khuyến nghị.
- Build gắn thêm dòng **Tài liệu tham khảo** và **Phụ lục**.
- Thân mục lục: mỗi dòng có số trang (leader chấm + số).
- TLTK và Phụ lục: có dòng, **không** điền số trang in.

## Số trang in trên trang

| Phạm vi | Số trang |
| --- | --- |
| Bìa, mục lục, danh mục | Không |
| Đặt vấn đề → hết Khuyến nghị | Ả Rập, bắt đầu 1 |
| TLTK, phụ lục | Không |

- Vị trí: **góc dưới bên phải** (`page_number.position: bottom_right`).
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
