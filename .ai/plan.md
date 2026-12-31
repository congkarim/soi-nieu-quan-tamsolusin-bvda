# Plan — C-T11

## Mục tiêu

Áp dụng danh mục bảng và biểu đồ chủ nhiệm đã duyệt trên `sim-v1.2`. Thêm bảng mô tả chiều dài và chiều rộng CT. Xuất bộ xem thử trình bày. Không đóng phase C.

## Phạm vi

- Giữ 18 bảng 3.1–3.18 và 10 biểu đồ 3.1–3.10
- Thêm Bảng 3.19 mô tả kích thước CT nguyên bản, chiều dài và chiều rộng
- Phân tích vẫn dùng đường kính lớn nhất
- Bảng cắt tầng giữ như đếm mô tả; nhóm tuổi và ngưỡng dưới 5 mm chỉ là cách trình bày
- Tuổi TB ± ĐLC; đường kính lớn nhất trung vị trên `sim-v1.2`
- Hình phân phối giữ trong bundle, không đưa hết vào bộ xem thử luận văn
- Không p-value; mọi số gắn SIM

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; p-value; so sánh tầng; đổi khóa SIM/VAR; sửa `sim-v1.0` / `sim-v1.1`.

## Dữ kiện khóa trước sửa

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.1` sha256 `8cccccbc96192881000515695e92e2e24c72dc3f2d750e35400256d007c69720`
- LOCK-SIM `sim-v1.2` sha256 `804eee30c07d29696ecf9e47ae70179bab4b48bdabe8d1c2154f671536f093c6`
- LOCK-REAL `OPEN`

## PLAN-FIRST

Phase chính: C. Agent: C3 phân tích bundle. Không mở khóa vì không đổi CSV/dictionary. Không đóng phase C.

## Kiểm tra

- `check_state.py` PASS; provenance PASS 35 file; `check_results_tables.py` PASS `sim-v1.2`, 19 bảng
- Bundle: 19 bảng `bang-3-1`–`bang-3-19`; 10 hình `hinh-3-1`–`hinh-3-10`; hình phân phối `hinh-phan-bo-*.png` trong bundle
- Xem thử: `analysis/reports/C-T11-xem-thu-bang-bieu.md`, `analysis/reports/C-T11-xem-thu-da-inject.md`, `output/C-T11-xem-thu-bang-bieu.docx`
- Checksum SIM và dictionary không đổi
- Phase C vẫn `DOING`
