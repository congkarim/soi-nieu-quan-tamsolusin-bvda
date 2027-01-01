# Plan — A-T31

## Mục tiêu

Ghi lời chủ nhiệm về các mục đo lường còn lại. Không tự điền. Không sửa dictionary. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

Đã chốt:
- Tuổi tính theo năm tuổi tròn trên hồ sơ điện tử: đúng.
- Cỡ sỏi làm tròn đến 0,1 mm: đúng.
- Nếu hồ sơ và phiếu phát thuốc ghi khác ngày, ngày bắt đầu là ngày dùng thuốc.
- Xác nhận hết sỏi bằng kết luận của bác sĩ chẩn đoán hình ảnh.
- Từ 2025 đến 12/2026 là hồi cứu; từ 01/2027 là tiến cứu. Không thêm ngày bắt đầu năm 2025.
- Bệnh viện có hẹn được CT hệ tiết niệu sau khi hết 30 viên: có.

Đang chờ làm rõ:
- “lấy phim gần mốc 30 ngày nhất”. Không khóa thành quy tắc 30 ngày lịch.
- “Chưa hiểu câu hỏi” về thời gian đến CT.
- “Có” kèm ví dụ đau quá mức, NKTN, bệnh nhân không muốn điều trị nội khoa. Không khóa là đã thu thập biến cố không dẫn đến dừng.

## Đã ghi

- Sáu mục đã chốt
- Ba mục đang chờ làm rõ

## Còn TODO

- Chọn phim khi có nhiều phim
- Cách tính thời gian đến CT
- Biến cố bất lợi không dẫn đến dừng
- Cách xử lý khi kết luận phim không rõ
- Thủ thuật không khớp ba mục
- Hòa chữ “quá 5 lần” và “tối đa 5 lần đặt”
- Mất theo dõi khi đã có CT
- Các TODO đo lường khác chưa được hỏi

## Ngoài phạm vi

Sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3; đánh STALE khi protocol chưa đổi.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
