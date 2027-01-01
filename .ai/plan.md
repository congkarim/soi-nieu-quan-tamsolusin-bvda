# Plan — A-T32

## Mục tiêu

Ghi ba đề xuất chủ nhiệm đã chọn thành quy tắc đã chốt. Không tự điền. Không sửa dictionary. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

- Chọn phim CT: lấy phim có ngày chụp gần nhất với ngày hết 30 viên. “30 ngày” chỉ là tên của mốc hết 30 viên. Nếu hai phim cách ngày hết 30 viên bằng nhau, lấy phim chụp sau. Kết luận hết sỏi vẫn theo bác sĩ chẩn đoán hình ảnh.
- Thời gian đến CT: số ngày từ ngày dùng thuốc đến ngày chụp CT. Cách đếm là ngày chụp trừ ngày dùng thuốc. Nếu hồ sơ và phiếu phát thuốc khác ngày, ngày bắt đầu vẫn là ngày dùng thuốc. Ngày đái ra sỏi không dùng để tính. Tính cho mọi người đã có phim CT sau điều trị, kể cả khi phim còn sỏi.
- Biến cố không dẫn đến dừng: có thu thập. Đau quá mức và nhiễm khuẩn tiết niệu vẫn thuộc nhóm lý do dừng đã chốt. Bệnh nhân không muốn điều trị nội khoa ghi là không tiếp tục điều trị. Biến cố không dẫn đến dừng là những gì hồ sơ hoặc bệnh nhân ghi nhận mà bệnh nhân vẫn uống đủ 30 viên. Chưa lập danh mục cố định tác dụng phụ của thuốc.
- Xóa ba TODO đã được thay bằng quy tắc.

## Đã ghi

- Ba quy tắc đã chốt

## Còn TODO

- Cách xử lý khi kết luận phim không rõ
- Ngày bắt đầu năm 2025 nếu cần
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
