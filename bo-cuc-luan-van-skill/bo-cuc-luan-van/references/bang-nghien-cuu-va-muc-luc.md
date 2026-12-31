# Bảng nghiên cứu và mục lục (v1.3)

Quy ước đề tài cơ sở (ADR-032). Script nằm ở repo dự án — **không** fork vào skill.

## Bảng nghiên cứu (L4 — `format_docx.format_tables`)

Áp dụng bảng kết quả/phương pháp; **bỏ qua** danh mục front-matter, glossary VT, khối chữ ký.

| Quy ước | Cách làm |
| --- | --- |
| Rộng vừa khổ chữ | `tblW` = bề rộng khung chữ (dxa từ lề); `tblLayout` fixed |
| Cột số | Detect ô ngắn kiểu `n` / `%` / `(n %)`; header gợi ý `n`, `%`, `KTC 95%`; ô mô tả dài (>~48 ký tự) → cột chữ |
| Độ rộng | Cột số: cố định ~1,8–2,4 cm; cột chữ: chia phần còn lại (cột 1/nhóm sàn ~2 cm) |
| Căn | Mọi ô `vAlign=center`; cột số + header `jc=center`; cột chữ trái |
| Gộp cột 1 | Chuỗi hàng liên tiếp cùng text (sau header) → `vMerge` restart/continue |
| Caption dính bảng | Từ `Bảng…` đến `w:tbl`: `keepNext` **mọi** đoạn cầu nối (ghi chú `*…*`, `Cửa sổ:…`, `Đơn vị…`) — không whitelist hẹp |
| Khoảng sau bảng | `space_before` đoạn ngay sau `w:tbl` ≥ `space_after_table_pt` (YAML, thường 12 pt) |
| Hàng / header | `cantSplit`; hàng 0 = `tblHeader` |

YAML gợi ý (`templates/format-luan-van.yaml` → `table:`): `width_mode`, `numeric_col_width_cm`, `merge_same_col1`, `prefer_keep_table_together`, `space_after_table_pt`, …

Script: `scripts/format_docx.py`.

## Mục lục (L2 — `fill_list_page_numbers.fill_toc`)

1. TOC sinh markdown list (`- […](#…)`) → Pandoc DOCX gắn `w:numPr` (bullet •/o/).
2. Khi điền số trang: **strip `numPr`**; thụt `left` theo cấp (0 / 360 / 720 twips); tab leader chấm + số; style `LV_Body_NoIndent` nếu có.
3. Cấp: `CHƯƠNG` / `ĐẶT VẤN ĐỀ` / `KẾT LUẬN` / `KHUYẾN NGHỊ` / `TÀI LIỆU THAM KHẢO` / `PHỤ LỤC` = 1; `x.y` = 2; `x.y.z` = 3.
4. Dòng TLTK và Phụ lục: **có trong mục lục**, **không** điền số trang in (`set_toc_paragraph_title_only`).

Script: `scripts/fill_list_page_numbers.py` (sau PDF lần 1, trước PDF lần 2).

## Kết luận và khuyến nghị

Sau Chương 4 Bàn luận:

```text
# KẾT LUẬN

…

# KHUYẾN NGHỊ

…
```

- Hai heading cấp 1 riêng; không `# Chương 5`, không `5.1` / `5.2`.
- Mục lục / ngắt trang nhận prefix `KẾT LUẬN` và `KHUYẾN NGHỊ`.
