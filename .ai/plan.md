# Plan — C-T19

## Mục tiêu

Cập nhật bộ biến và bảng theo yêu cầu mới: thêm đoạn sỏi lúc chọn, sinh SIM mới `sim-v1.6`, tách LV-1, đổi tiêu đề LV-3, và bổ sung bảng so sánh tỷ lệ đào thải theo nhóm với giá trị p tham khảo trên dữ liệu SIM. Phase C vẫn `DOING`.

## Phạm vi

- Dictionary + script sinh SIM + script phân tích bảng LV và báo cáo xem thử
- Bundle `analysis/outputs/sim-v1.6/` và bộ xem thử LV

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; merge PR.

## Dữ kiện khóa lúc bắt đầu

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.5`; LOCK-SIM `sim-v1.6`; LOCK-REAL OPEN
- Binding SIM / `sim-v1.6`

## PLAN-FIRST

Phase chính: C. Agent: C1 dictionary, C2 sinh SIM, C3 phân tích bảng.

Định nghĩa đã chốt:

- Tiêu đề bảng LV giữ phần đã duyệt và thêm hậu tố `(n = …)`.
- Bỏ cột `n` trong bảng LV.
- Tách LV-1 thành bảng đặc điểm người bệnh và bảng đặc điểm sỏi.
- Thêm biến đoạn sỏi lúc chọn: đoạn chậu hoặc đoạn sát bàng quang.
- Giữ các bảng rút gọn, thêm một bảng so sánh tỷ lệ đào thải theo nhóm với giá trị p tham khảo trên dữ liệu SIM.

## Kiểm tra

- Checksum khóa cập nhật theo var-v1.5 và sim-v1.6
- `check_state.py`, provenance, `check_results_tables.py`
- Bộ xem thử LV dùng `sim-v1.6`, nhãn SIM, tiêu đề có hậu tố mẫu số, có bảng so sánh theo nhóm
