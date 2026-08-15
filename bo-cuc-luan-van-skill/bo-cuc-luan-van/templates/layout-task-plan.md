# Plan task bố cục

## Mục tiêu lần này

- Khối: …
- Kết quả mong muốn trên PDF: …

## Phạm vi

- Trong phạm vi: …
- Ngoài phạm vi: số liệu, citation, prose khoa học, bài báo (trừ khi được mở)

## Pipeline đã dò (Bước 0)

- Quy định: …
- Build: …
- Config: …
- Reference: …
- Post-process: …
- PDF hiện tại: …

## Điểm lệch đã thấy

1. …

## Lớp sửa dự kiến

- [ ] L1 Markdown
- [ ] L2 Build
- [ ] L3 reference.docx
- [ ] L4 YAML / format_docx.py

File sẽ sửa: …

## Dữ kiện khóa

- Inventory / số liệu khóa: không đổi
- Tên bảng/hình: không đổi
- Citation keys: không đổi

## Cách kiểm tra

```sh
# build theo script dự án
python3 …/inspect_pdf_layout.py <pdf>
python3 …/check_layout_only.py <pdf_truoc> <pdf_sau>
```

## Đầu ra

- Bản PDF cập nhật
- Báo cáo: đã sửa / còn lệch / bước tiếp
