# Plan — A-T29

## Mục tiêu

Hoàn tất ghi tuổi trên EMR và loại sỏi > 10 mm. Ghi câu chủ nhiệm trả lời “Nhận” về sỏi đúng 10 mm. Không tự điền. Không sửa dictionary. Không lập dàn ý.

## Phạm vi

- Ghi nguyên văn lượt trước: “Tuổi tính trên emr, sỏi >10 ví dụ 10,1 cung. Loại”.
- Chữ “cung” giữ đúng chữ đã viết; ý là cũng loại.
- Tuổi tính trên EMR. Giữ chỉ tính >= 18 tuổi. Không chọn ngày lấy tuổi trên EMR.
- Sỏi > 10, ví dụ 10,1, cũng loại. Giữ “kth dưới 10mm”.
- Ghi câu đã hỏi: sỏi đúng 10 mm thì nhận hay loại?
- Ghi câu trả lời: “Nhận”.
- Áp: sỏi đúng 10 mm thì nhận.
- Giữ nguyên văn “kth dưới 10mm” và “sỏi >10 ví dụ 10,1 cũng loại”.
- Không đổi cách đo kích thước lớn nhất trên CT.
- Không đặt cách làm tròn ngoài ví dụ 10,1.

## Đã ghi

- Lời nguyên văn tuổi EMR và sỏi > 10
- Câu hỏi và câu trả lời về sỏi đúng 10 mm
- Áp nhận sỏi đúng 10 mm

## Còn TODO

- Ngày lấy tuổi trên EMR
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
