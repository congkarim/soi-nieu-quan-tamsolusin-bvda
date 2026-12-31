# Lỗi bố cục thường gặp

| Lỗi quan sát trên PDF | Nguyên nhân khả dĩ | Lớp sửa |
| --- | --- | --- |
| Mục lục dài hàng chục trang, mỗi trang 1 dòng | `page_break_before` áp lên dòng TOC có prefix `CHƯƠNG`/`DANH MỤC` | L4: chỉ ngắt trang với style H1/`LV_Chapter`, không áp Normal/list |
| `## Kết luận` tạo trang trắng sau tiêu đề chương | Prefix `KẾT LUẬN` khớp cả H2 → page break kép | L4: major break chỉ H1/chapter/appendix |
| Section Ả Rập bắt đầu sớm (trong TOC/danh mục) | `find_paragraph_elem("ĐẶT VẤN ĐỀ")` khớp dòng TOC trước heading thật | L4: tìm marker chỉ trên heading styles |
| TLTK sau phụ lục / thiếu heading | Citeproc cuối file; thiếu `# TÀI LIỆU THAM KHẢO` + `{#refs}` | L2 |
| Còn phụ bìa / cảm ơn / cam đoan trong bản cơ sở | File còn trong mảng FRONT hoặc stub chưa xóa | L2: bỏ khỏi FRONT; xóa stub (ADR-032) |
| Khung bìa tràn sang danh mục viết tắt | `cover.end_marker` còn `PHỤ BÌA` trong khi không còn phụ bìa | L4 YAML: `end_marker: DANH MỤC CHỮ VIẾT TẮT` |
| Số Ả Rập trùm phụ lục | Marker `end_arabic_before` không tìm thấy TLTK | L2 heading + L4 section |
| Số trang sai vị trí (trên giữa vs dưới phải) | `page_number.position` / header vs footer | L4 YAML + `configure_page_number` |
| Khung bìa sát mép / LO PDF lệch lề dưới | `pgBorders` + `offsetFrom=text` LibreOffice không tôn trọng cạnh dưới | L4: hai `v:rect` neo header (ngoài đậm, trong mỏng), lề bìa riêng |
| Chữ «Logo …» dưới ảnh bìa | Alt/caption Pandoc từ `![Logo …](file)` | L1: `![](file)`; L4 xóa đoạn caption sót |
| Logo lệch phải dù căn giữa | Đoạn ảnh mang `LV_Body` (firstLine ~1 cm) | L4: `LV_Body_NoIndent` + `firstLine=0` sau `map_styles` |
| Bảng cắt hàng giữa trang | Thiếu `cantSplit` / keep caption | L4 |
| Hình mồ côi / chú thích tách trang | keep-with-next trên drawing + caption dưới hình | L4 + L1 |
| Heading chương không căn giữa / sai style | Map style `LV_Chapter` | L3 + L4 map |
| Trang trắng thừa sau major break | Page break trùng section break hoặc H2 | L4 |
| Tóm tắt VI/EN không có trong PDF | Cố ý không ghép vào đóng quyển; dùng cho bài báo | L2 (không thêm) |
| Dòng `Skip (danh mục…)` / path file trong PDF | `echo` log nằm trong khối `{ … } > $COMBINED` | L2: `echo … >&2` |
| Danh mục bảng/hình dạng 3 cột có viền + tiêu đề | `format_tables` áp border mọi bảng | L1 bảng 2 cột; L4 `format_front_list_tables` (nil border, col1 both) |
| Số trong danh mục/mục lục sai sau khi đổi footer | Fill đọc số ở **đầu** trang | L2/L4: offset từ trang Đặt vấn đề |
| Mục lục thiếu TLTK / Phụ lục | Build chưa gắn hai dòng sau Pandoc TOC | L2: append TLTK + Phụ lục vào `_toc_pre_data.md` |
| TLTK / Phụ lục bị điền số trang in | `fill_toc` không loại trừ | L2: `set_toc_paragraph_title_only` |
| Trang «DANH MỤC BIỂU ĐỒ» trống / placeholder | Vẫn ghép file không có mục thật | L2: `is_empty_object_list` — bỏ qua file |
| Tên bảng một trang, bảng trang sau | `keepNext` đứt vì dòng *Đơn vị…* xen giữa | L4: keep chuỗi caption → ghi chú → bảng |
| Cột n/% quá rộng / cột mô tả hẹp | Autofit đều mọi cột | L4: cột số `tcW` cố định; cột chữ chia phần còn lại |
| Cột «Nhóm» lặp từng hàng | Markdown pipe không `rowspan` | L4: `vMerge` chuỗi ô cột 1 trùng |
| Đoạn văn sát đáy bảng | Không `space_before` sau `w:tbl` | L4: `space_after_table_pt` |
| Mục lục còn • / o /  | Pandoc list → `w:numPr`; fill chỉ đổi chữ/tab | L2: `strip_list_numbering` trong `fill_toc` |
| KL/KN vẫn «Chương 5» / 5.1–5.2 | Stub cũ chưa tách heading | L1: `# KẾT LUẬN` + `# KHUYẾN NGHỊ` |

Cập nhật bảng này sau mỗi lần sửa lỗi thực tế trên repo.
