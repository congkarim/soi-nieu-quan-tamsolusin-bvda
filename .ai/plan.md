# Plan — A-T33

## Mục tiêu

Sửa mục “Đang chờ làm rõ” để nói điểm 4, 6 và 8 đã được chốt bằng ba đề xuất chủ nhiệm chọn. Giữ nguyên văn lời cũ. Không đổi quy tắc đã chốt. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

- Giữ nguyên văn lời cũ ở điểm 4, 6 và 8.
- Ghi điểm 4 đã được chốt bằng đề xuất chọn phim CT.
- Ghi điểm 6 đã được chốt bằng đề xuất thời gian đến CT.
- Ghi điểm 8 đã được chốt bằng đề xuất biến cố không dẫn đến dừng.
- Cập nhật bản sao store.

## Đã ghi

- Ba quy tắc đã chốt, không đổi

## Còn TODO

- Cách xử lý khi kết luận phim không rõ
- Ngày bắt đầu năm 2025 nếu cần
- Thủ thuật không khớp ba mục
- Hòa chữ “quá 5 lần” và “tối đa 5 lần đặt”
- Mất theo dõi khi đã có CT
- Các TODO đo lường khác chưa được hỏi

## Ngoài phạm vi

Đổi quy tắc đã chốt; sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3; đánh STALE khi protocol chưa đổi; đóng bước biến.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
