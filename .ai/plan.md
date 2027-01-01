# Plan — A-T35

## Mục tiêu

Ghi ba đề xuất chủ nhiệm đã chọn thành quy tắc đã chốt. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

- Mã nghiên cứu: mỗi người một mã `NC-` và bốn chữ số theo thứ tự vào nghiên cứu, ví dụ `NC-0001`. Mã không lấy từ họ tên, số hồ sơ hay địa chỉ. Bảng đối chiếu định danh giữ ngoài bộ phân tích và ngoài Git.
- Khi có nhiều lý do dừng, chọn một lý do chính theo thứ tự: nhiễm khuẩn, rồi đau không kiểm soát, rồi chức năng thận xấu đi. Vẫn ghi đủ các lý do đã có. Can thiệp ghi riêng, không đưa vào thứ tự lý do dừng.
- Đau không kiểm soát: chỉ dùng nhập viện điều trị vì đau, và quá 2 lần đặt voltarel trong ngày. Số 5 không phải quy tắc. Giữ nguyên văn lời cũ có số 5, nhưng không áp số 5.
- Giữ mở: “Ghi thêm”; “Chắc chắn đủ”.

## Ngoài phạm vi

Bịa quy tắc; tự điền hai mục còn mở; sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3; đánh STALE khi protocol chưa đổi; đóng bước biến.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
