# Plan — A-T39

## Mục tiêu

Ghi lời làm rõ về người hồi cứu đã có CT mà được đánh dấu mất theo dõi. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

- Câu đã hỏi: người hồi cứu đã có phim CT nhưng được đánh dấu mất theo dõi vẫn được tính vào mẫu phân tích kết cục vì đã có phim CT, đúng không?
- Chủ nhiệm trả lời: “Đúng”.
- Áp: người hồi cứu đã có phim CT, dù được đánh dấu mất theo dõi, vẫn vào mẫu phân tích kết cục.
- Ghi những gì hồ sơ còn có, theo lời trước: “Nếu là bn hồi cứu thì có gì ghi cái đó”.
- Không có CT thì vẫn loại khỏi nghiên cứu. Hết sỏi vẫn chỉ xác nhận bằng CT.
- Không tự mở rộng sang nhánh tiến cứu. Phần tiến cứu ghi rõ là chủ nhiệm chưa nói.
- Giữ quy tắc vừa chốt. Đề xuất kiểm định vẫn chưa khóa.

## Ngoài phạm vi

Mở rộng sang tiến cứu; đổi quy tắc vừa chốt; khóa đề xuất kiểm định; sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3; đánh STALE khi protocol chưa đổi; đóng bước biến.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib` không đổi
- Bước biến chưa đóng
