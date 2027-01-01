# Plan — C-T18

## Mục tiêu

Rút gọn nội dung bộ bảng LV từ bundle `sim-v1.5` theo góp ý chủ nhiệm, chỉ giữ chỉ số có ý nghĩa; vẫn giữ `(n = …)` ở tiêu đề và bỏ cột `n`. Giữ khóa hiện tại `var-v1.4` và `sim-v1.5`. Phase C vẫn `DOING`.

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

- Tiêu đề bảy bảng LV giữ nguyên phần đã duyệt, thêm hậu tố `(n = …)`.
- Bỏ cột `n` trong bảng LV.
- Lọc bỏ hàng lặp/hàng kỹ thuật trong bộ gọn, dồn phần kỹ thuật vào chú thích.
- Giữ các chỉ số chính: LV-1 đặc điểm nền; LV-2 chiều rộng; LV-3 tamsulosin/giảm đau/Voltaren; LV-4 đào thải chính; LV-5 số ngày và mốc tích lũy; LV-6 vị trí và biến thiên kích thước chưa ra; LV-7 theo dõi chung và creatinin CT kết cục.

Không thay đổi dữ liệu SIM và không sinh lại CSV nếu chỉ đổi trình bày.

## Kiểm tra

- Checksum khóa giữ nguyên
- `check_state.py`, provenance, `check_results_tables.py`
- Bộ xem thử LV dùng `sim-v1.5`, nhãn SIM, bảy tiêu đề đã duyệt + hậu tố mẫu số, bảng gọn theo chỉ số có ý nghĩa
