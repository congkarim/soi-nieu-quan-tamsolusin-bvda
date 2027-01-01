# Plan — A-T25

## Mục tiêu

Ghi lời chủ nhiệm về tuổi và cỡ sỏi. Đề xuất danh mục can thiệp lấy sỏi. Không tự điền. Không sửa dictionary. Không lập dàn ý.

## Phạm vi

- Ghi “Tuổi: chỉ tính >= 18 tuổi”. Không chọn ngày tính tuổi.
- Ghi “Sỏi: kth dưới 10mm”. Giữ đo kích thước lớn nhất trên CT. Không đổi thành “≤ 10 mm”.
- Đề xuất danh mục can thiệp chỉ từ nguồn đã xác minh trong 15 nguồn đã chấp nhận, nếu nguồn nêu loại can thiệp.
- Danh mục chỉ gồm can thiệp đã làm. Chỉ ghi ĐỀ XUẤT.

## Đã ghi

- Hai lời tuổi và cỡ sỏi
- ĐỀ XUẤT bốn mục trình bày, kèm nguồn đã mở lại
- Ngày tính tuổi và cách làm tròn còn TODO

## Còn TODO

- Ngày tính tuổi
- Cách làm tròn cỡ sỏi
- Duyệt danh mục can thiệp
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
