# Plan — A-T19

## Mục tiêu

Ghi chấp nhận đề xuất đọc độ thận giãn. Không sửa dictionary. Không lập dàn ý.

## Đã ghi

- Đề xuất đọc độ đã có trong hồ sơ trước khi ghi chấp nhận
- Dừng điều trị khi báo cáo siêu âm hoặc báo cáo CT kết luận thận giãn độ SFU 2 trở lên
- Chỉ lấy kết luận đã ghi trên báo cáo; không suy độ nếu báo cáo chỉ ghi thận giãn mà không ghi độ
- Một trong hai phương tiện kết luận độ 2 trở lên thì dừng, dù phương tiện kia không kết luận như vậy
- Báo cáo không ghi độ: ghi thiếu độ, không ghi là không phải dừng vì thận giãn

## Còn TODO

- Hòa chữ “quá 5 lần” và “tối đa 5 lần đặt”
- Mất theo dõi khi đã có CT
- Các TODO đo lường khác chưa được hỏi
- Duyệt bộ biến và bộ bảng

## Ngoài phạm vi

Sửa dictionary, SIM, bảng, `library.bib`, protocol; thêm nguồn đề xuất vào `library.bib`; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
