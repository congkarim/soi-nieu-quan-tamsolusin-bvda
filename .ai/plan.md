# Plan — A-T27

## Mục tiêu

Ghi xác nhận đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp. Không tự điền. Không sửa dictionary. Không lập dàn ý.

## Phạm vi

- Ghi câu hỏi và câu trả lời “Có tính”.
- Áp: đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp.
- Giữ danh mục đã ghi: mổ mở lấy sỏi; nội soi lấy sỏi; đặt stent JJ.
- Không tự thêm thủ thuật khác.

## Đã ghi

- Câu hỏi và câu trả lời
- Áp dụng vào cách đo kết cục cần can thiệp
- Danh mục ba mục giữ nguyên

## Còn TODO

- Thủ thuật không khớp ba mục
- Ngày tính tuổi
- Cách làm tròn cỡ sỏi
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
