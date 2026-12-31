# Plan — C-T10

## Mục tiêu

Sinh lại dữ liệu mô phỏng `sim-v1.2` theo quy tắc đo sỏi, khóa lại SIM, phân tích trên đường kính lớn nhất. Lập kế hoạch trình bày bảng và biểu đồ, chưa coi là bản đã duyệt. Không đóng phase C.

## Phạm vi

- PLAN-FIRST rồi mở khóa SIM theo `lock_data.py`
- Giữ nguyên `sim-v1.0` và `sim-v1.1`
- Sinh `sim-v1.2` seed mới; n mô phỏng không phải cỡ mẫu nghiên cứu; nhãn SIM
- CT dạng A × B: dài = số lớn, rộng = số nhỏ, đường kính lớn nhất = số lớn; không lấy trung bình
- Phân tích dùng đường kính lớn nhất; KTC 95% một tỷ lệ hoặc một trung vị; không p-value
- Khóa lại LOCK-SIM `sim-v1.2`; không đổi dictionary nếu không bắt buộc
- Kế hoạch bảng/biểu đồ dựa trên bundle mới, phục vụ mục tiêu đã khóa

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; p-value; so sánh tầng; sửa `sim-v1.0` / `sim-v1.1`.

## Dữ kiện khóa trước sửa

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.1` sha256 `8cccccbc96192881000515695e92e2e24c72dc3f2d750e35400256d007c69720`
- LOCK-SIM `sim-v1.1` sha256 `addf07ea7ff11a761c68d1c6a848b010c76e3a3d1d0bf871b90d287f2d91d14b`
- LOCK-REAL `OPEN`

## PLAN-FIRST

Phase chính: C. Agent: C2 sinh SIM, C3 phân tích, C4 khóa. Dictionary `var-v1.1` đã có cột đo CT nên không mở LOCK-VAR. Không đóng phase C.

## Tham số SIM mới

- Phiên bản: `sim-v1.2`
- Seed: `2026123110` (seed mới, khác `20261231`)
- `n_sim`: 20 — không phải cỡ mẫu nghiên cứu
- Sinh A × B lúc chọn cho mọi dòng SIM để thực hành đủ bốn trường đo; đây là giả định mô phỏng, không phải dữ liệu CT thật

## Kiểm tra

- `check_state.py` PASS; provenance PASS 35 file; `check_results_tables.py` PASS `sim-v1.2`, 18 bảng
- LOCK-SIM `sim-v1.2` sha256 `804eee30c07d29696ecf9e47ae70179bab4b48bdabe8d1c2154f671536f093c6`
- `sim-v1.0` và `sim-v1.1` giữ checksum cũ; dictionary `var-v1.1` không đổi
- Lúc chọn đủ hai chiều: 20/20; sau theo dõi khi chưa ra: 12/12
- Phase C vẫn `DOING`; kế hoạch bảng/biểu đồ chưa duyệt

