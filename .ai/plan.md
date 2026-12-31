# Plan — C-T9

## Mục tiêu

Áp dụng quy tắc đo sỏi đã được chủ nhiệm xác nhận. Mở khóa biến và SIM, cập nhật dictionary và CSV dẫn xuất từ SIM hiện có, khóa lại, chạy lại bảng trên đường kính lớn nhất.

## Phạm vi

- Ghi quy tắc đo vào protocol, dictionary, codebook, ADR
- Biến mới: kích thước CT nguyên bản, chiều dài, chiều rộng, đường kính lớn nhất; giữ `co_soi_luc_chon_mm` ánh xạ từ đường kính lớn nhất
- CSV dẫn xuất `sim-v1.1` từ `sim-v1.0`; không bịa cặp kích thước
- Khóa lại LOCK-VAR `var-v1.1` và LOCK-SIM `sim-v1.1`
- Phân tích lại bảng trên đường kính lớn nhất; giữ trung vị nếu hình lệch hoặc hai đỉnh; KTC một tỷ lệ hoặc một trung vị; không p-value

## Ngoài phạm vi

Dữ liệu người bệnh thật; Phase D/E/F; bịa A × B; lấy trung bình hai kích thước; p-value; so sánh tầng.

## Dữ kiện khóa trước sửa

- LOCK-VAR `var-v1.0` sha256 `a4197cabeb95e60636034d1c45cd31cdf5f08a6b8fa4558d1bd828da87bce230`
- LOCK-SIM `sim-v1.0` sha256 `f5ce3759bb3fb58c96e770cdf529d5c2e286007cf7991651de0de8ea52318259`
- CSV hiện chỉ có một số cỡ, không có mô tả A × B

## Quy tắc đo đã xác nhận

- Ghi kích thước CT nguyên bản, chiều dài mm, chiều rộng mm, đường kính lớn nhất mm
- A × B: dài = số lớn hơn, rộng = số nhỏ hơn, đường kính lớn nhất = số lớn hơn
- Một kích thước: đường kính lớn nhất = số đó; chiều còn lại trống; không suy diễn
- Không lấy trung bình hai kích thước; không bịa khi CT thiếu; không rõ thì cần xác minh
- Đường kính lớn nhất là biến phân tích chính; giữ CT gốc để đối chiếu
- SIM hiện tại: nguyên bản và đường kính lớn nhất = giá trị hiện có; dài và rộng trống

## PLAN-FIRST

Phase chính: C. Agent: C1, C2, C4, C3. Không mở D/E. Không sửa dữ liệu gốc người bệnh.

## Kiểm tra

`check_state.py` PASS. Provenance PASS 35 file. `check_results_tables.py` PASS `sim-v1.1`, 18 bảng.

- LOCK-VAR `var-v1.1` sha256 `8cccccbc96192881000515695e92e2e24c72dc3f2d750e35400256d007c69720`
- LOCK-SIM `sim-v1.1` sha256 `addf07ea7ff11a761c68d1c6a848b010c76e3a3d1d0bf871b90d287f2d91d14b`
- Lúc chọn: chiều dài trống 20/20; chiều rộng trống 20/20
- Sau theo dõi khi có cỡ: dài/rộng trống 12/12
- Bảng 3.2: trung vị 6,0 (4,6–7,1); KTC 95% trung vị 4,6–7,1; hình hai đỉnh
