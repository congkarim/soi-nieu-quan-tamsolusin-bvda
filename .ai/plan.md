# Plan — C-T17

## Mục tiêu

Sửa cách trình bày bộ bảng LV từ bundle `sim-v1.5` theo góp ý chủ nhiệm, không đổi dữ liệu: thêm `(n = …)` ở tiêu đề, bỏ cột `n`, nhóm các hàng cùng nội dung. Giữ khóa hiện tại `var-v1.4` và `sim-v1.5`. Phase C vẫn `DOING`.

## Phạm vi

- Script phân tích bảng LV và các file báo cáo xem thử liên quan
- Bundle `analysis/outputs/sim-v1.5/` và bộ xem thử LV-1 đến LV-7

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; p-value; đổi CSV SIM; merge PR.

## Dữ kiện khóa lúc bắt đầu

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.4`; LOCK-SIM `sim-v1.5`; LOCK-REAL OPEN
- Binding SIM / `sim-v1.5`

## PLAN-FIRST

Phase chính: C. Agent: C3 phân tích trình bày bảng.

Định nghĩa đã chốt:

- Tiêu đề bảy bảng LV giữ nguyên phần đã duyệt, chỉ thêm hậu tố `(n = …)`.
- LV-2 và LV-6 dùng mẫu số đúng nhóm chưa ra cho các hàng liên quan, giải thích mẫu số phụ ở chú thích.
- Bỏ cột `n` trong bảng LV.
- Nhóm các hàng theo cụm nội dung để dễ đọc.

Không thay đổi dữ liệu SIM và không sinh lại CSV nếu chỉ đổi trình bày.

## Kiểm tra

- Checksum khóa giữ nguyên
- `check_state.py`, provenance, `check_results_tables.py`
- Bộ xem thử LV dùng `sim-v1.5`, nhãn SIM, bảy tiêu đề đã duyệt + hậu tố mẫu số
