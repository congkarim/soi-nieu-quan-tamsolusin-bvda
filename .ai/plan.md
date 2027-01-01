# Plan — A-T24

## Mục tiêu

Ghi xác nhận hồi cứu chỉ nhận người dùng đúng phác đồ. Không tự điền. Không sửa dictionary. Không lập dàn ý.

## Đã ghi

- Câu đã hỏi về lời hồi cứu “thuốc có tamsulosin” và phác đồ tamsulosin 0,4 mg, uống 1 viên mỗi ngày, buổi sáng
- Chủ nhiệm trả lời: “Đúng: hồi cứu chỉ nhận người có dùng thuốc đó.”
- Điểm c: hồi cứu chỉ nhận người dùng đúng phác đồ tamsulosin 0,4 mg, uống 1 viên mỗi ngày, buổi sáng
- Lời cũ “thuốc có tamsulosin” giữ nguyên

## Còn TODO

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
