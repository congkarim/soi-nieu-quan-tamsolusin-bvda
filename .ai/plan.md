# Plan — A-T30

## Mục tiêu

Ghi câu chủ nhiệm trả lời về ngày lấy tuổi trên hồ sơ điện tử. Không tự điền. Không sửa dictionary. Không lập dàn ý.

## Phạm vi

- Ghi câu đã hỏi: tuổi trên hồ sơ điện tử lấy tại ngày nào?
- Ghi câu trả lời: “Lấy tại thời điểm khám dùng thuốc”.
- Áp: tuổi trên EMR lấy tại thời điểm khám dùng thuốc.
- Giữ lời cũ: chỉ tính >= 18 tuổi; tuổi tính trên EMR.
- Không tự chọn cách tính năm tuổi tròn.

## Đã ghi

- Câu hỏi và câu trả lời về ngày lấy tuổi trên EMR
- Áp lấy tuổi tại thời điểm khám dùng thuốc

## Còn TODO

- Cách tính năm tuổi tròn
- Cách làm tròn ngoài ví dụ 10,1
- Thủ thuật không khớp ba mục
- Hòa chữ “quá 5 lần” và “tối đa 5 lần đặt”
- Mất theo dõi khi đã có CT
- Các TODO đo lường khác chưa được hỏi

## Ngoài phạm vi

Sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
