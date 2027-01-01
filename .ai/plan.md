# Plan — A-T9

## Mục tiêu

Ghi phần kết cục và thiết kế chủ nhiệm đã chốt. Không khóa protocol khi còn điểm mở.

## Phạm vi

- Trạng thái quản lý Phase A
- Báo cáo phương án kết cục

## Ngoài phạm vi

Chốt tên; sửa protocol, dictionary, SIM, bảng; lập dàn ý; mở Phase D/E/F; merge PR #2.

## Đã chốt

- Thiết kế: tiến cứu kết hợp hồi cứu
- Hồi cứu: chỉ người dùng thuốc đúng phác đồ và có CT hệ tiết niệu xác nhận hết sỏi trong 1 tháng dùng thuốc
- Kết cục chính: KC-1, hết sỏi trên phim tại một mốc cố định

## Còn mở

- Loại phim phần tiến cứu
- Mẫu số người không có phim hoặc mất theo dõi
- Kết cục phụ
- Tên đề tài

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Protocol, dictionary, CSV, bảng không đổi
