# Plan — C-T12

## Mục tiêu

Áp dụng định nghĩa chủ nhiệm đã chốt: chỉ công nhận sỏi đã ra khi CT tiết niệu không cản quang không còn sỏi niệu quản. Cập nhật đề cương và từ điển, sinh `sim-v1.3`, khóa lại, phân tích lại, xuất bộ xem thử LV-1 đến LV-7. Không đóng phase C.

## Phạm vi

- Sửa PICO, p2, đề cương, dictionary, codebook, phiếu cho khớp định nghĩa CT
- Ghi ADR quyết định
- Mở khóa VAR và SIM; giữ `sim-v1.0`, `sim-v1.1`, `sim-v1.2`
- Sinh `sim-v1.3` nhãn SIM; n không phải cỡ mẫu; dòng đã ra có CT xác nhận
- Ngày báo vẫn ghi để dừng thuốc; số ngày tống sỏi lấy ngày CT xác nhận
- Người báo ra nhưng không có CT: không ghi đã ra; không bịa CT
- Đơn vị phân tích: người bệnh; biến cỡ chính: đường kính lớn nhất; quy tắc A × B giữ nguyên
- Bộ xem thử gọn LV-1 đến LV-7; bảng cắt tầng giữ kiểm toán nội bộ
- Không p-value

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; p-value; so sánh tầng; sửa CSV lịch sử `sim-v1.0` / `sim-v1.1` / `sim-v1.2`.

## Dữ kiện khóa trước sửa

- `active_phase` C; Phase C `DOING`
- Trước sửa: LOCK-VAR `var-v1.1`; LOCK-SIM `sim-v1.2`; LOCK-REAL `OPEN`
- Sau khóa: LOCK-VAR `var-v1.2`; LOCK-SIM `sim-v1.3` seed `2026123113` n=20; LOCK-REAL `OPEN`

## PLAN-FIRST

Yêu cầu chạm đề cương và dữ liệu. Phase chính: C, vì việc khóa VAR/SIM, sinh SIM và phân tích. Cập nhật file đề cương theo xác nhận chủ nhiệm, không mở lại cổng A, không đổi `active_phase`. Agent: A cập nhật protocol, C1 dictionary, C2 sinh SIM, C3 phân tích, C4 khóa.

Định nghĩa áp dụng:

- Chỉ công nhận sỏi đã ra khi CT tiết niệu không cản quang không còn sỏi niệu quản
- Người báo ra trước 1 tháng: CT ngay khi báo
- Người chưa báo ra: CT ở mốc 1 tháng
- Kết cục phụ lấy ngày CT xác nhận, không lấy ngày báo
- Ngày báo vẫn ghi để dừng thuốc
- Báo ra nhưng không có CT: không ghi đã ra; không bịa CT

Thêm biến `ngay_bao_soi_ra` vì định nghĩa mới bắt buộc tách ngày báo và ngày CT. `ngay_soi_ra` đổi nghĩa thành ngày CT xác nhận sỏi đã ra.

## Kiểm tra

- `check_state.py`, provenance, `check_results_tables.py`
- Checksum `sim-v1.0` / `v1.1` / `v1.2` giữ nguyên
- Mọi dòng `soi_da_ra=1` trên `sim-v1.3` có CT xác nhận không còn sỏi
- Phase C vẫn `DOING`
