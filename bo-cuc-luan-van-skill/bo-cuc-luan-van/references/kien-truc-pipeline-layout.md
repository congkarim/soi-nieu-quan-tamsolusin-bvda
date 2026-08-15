# Kiến trúc pipeline layout (4 lớp)

```text
Markdown (L1) ──► build script / Pandoc (L2) ──► reference.docx styles (L3)
                                                      │
                                                      ▼
                                            YAML + format_docx.py (L4)
                                                      │
                                                      ▼
                                         DOCX → PDF → fill số trang → PDF
```

## Lớp 1 — Nguồn Markdown

- File trong `manuscript/front-matter/`, `chapters/`, `appendices/`.
- Heading `#` / `##` quyết định mục lục và page-break major.
- Caption bảng/hình, kích thước ảnh Pandoc `{width=…}`.
- Danh mục bảng/hình: bảng 2 cột (tên đầy đủ \| ……); không nhét trang trống khi không có mục.
- Kết luận/kiến nghị: `# CHƯƠNG 5. …` (+ mục `5.1` / `5.2`) nếu đánh số đồng bộ các chương.
- **Không** nhét số liệu mới; chỉ cấu trúc / xuống dòng / thứ tự đoạn trong phần.

## Lớp 2 — Build / ghép

- Script kiểu `scripts/build_pre_data.sh`: mảng `FRONT`, `BODY`, TOC, bibliography.
- Thứ tự file = thứ tự phần trong bản in.
- **`TOC_SOURCES`:** chỉ Đặt vấn đề → chương → Kết luận/kiến nghị (không danh mục, TLTK, phụ lục).
- **Danh mục đối tượng:** bỏ qua file không có dòng mục thật (`is_empty_object_list`).
- Pandoc: `--reference-doc`, `--citeproc`, `--bibliography`, `--csl`, `--resource-path`.
- Vị trí TLTK: heading + div `{#refs}` **trước phụ lục**.
- Log trong khối ghép combined: chỉ `>&2` (tránh lọt chữ Skip/ERROR vào bản in).

### Hai lần PDF khi điền số trang

```text
MAKE_PDF=1:
  soffice → PDF
  python3 scripts/fill_list_page_numbers.py DOCX PDF   # offset từ Đặt vấn đề
  soffice → PDF (lần 2)
```

## Lớp 3 — Style reference.docx

- Style `LV_*` (body, chapter, table title, figure title, reference…).
- Font / cỡ / giãn dòng / căn lề đoạn.
- Tạo lại bằng script `build_reference_docx.py` khi đổi style hệ thống.

## Lớp 4 — YAML + post-process

- `templates/format-luan-van.yaml`: lề, số trang (`bottom_right` trên đề tài này), khung bìa, map style, bảng nghiên cứu (`width_mode`, cột số cố định, `merge_same_col1`, `space_after_table_pt`, …), widows.
- `scripts/format_docx.py`: section breaks, footer/header PAGE, cover frame VML, major page breaks, keep-with-next (caption bảng → mọi ghi chú → `w:tbl`), khối chữ ký cảm ơn/cam đoan, `format_tables` (research), `format_front_list_tables`, glossary VT.
- `scripts/fill_list_page_numbers.py`: điền số danh mục + mục lục; **strip `w:numPr`** trên TOC; thụt lề theo cấp heading.

### Cảnh báo

`page_break_before` theo prefix text (`CHƯƠNG`, `DANH MỤC`, …) **không** được áp vào dòng mục lục — phải loại trừ đoạn thuộc khối TOC / style TOC.

Logo / drawing trên bìa: sau `map_styles` phải siết lại `LV_Body_NoIndent` (tránh firstLine).

Kết luận/kiến nghị: ưu tiên heading `# CHƯƠNG 5. …` (L1) để đồng bộ mục lục và `LV_Chapter`.

## Nguyên tắc chọn lớp

| Triệu chứng | Lớp ưu tiên |
| --- | --- |
| Thiếu/sai thứ tự phần | L2 (+ L1 nếu file chưa có) |
| Font/cỡ/heading lệch | L3 |
| Lề, khung bìa, số trang, section | L4 |
| Caption / ảnh / xuống dòng trong chương | L1 |
| Mục lục dài bất thường / trang gần trống | L4 (page break) hoặc L2 (TOC) |
| Số mục lục/danh mục sai | L2 fill offset + rebuild PDF |
| Dòng log build trong PDF | L2 `echo >&2` |
| Bullet •/o trên mục lục | L2 fill: strip `numPr` |
| Bảng lệch cột / tên tách trang | L4 `format_tables` + keep caption |
