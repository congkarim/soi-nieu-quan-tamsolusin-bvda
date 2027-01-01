# Plan — A-T40

## Mục tiêu

Ghi hai mục chủ nhiệm đã chọn thành quy tắc đã chốt. Không lập dàn ý. Không đóng bước biến.

## Phạm vi

- Kiểm định: chủ nhiệm chọn “Đồng ý đề xuất Chi-square và Fisher exact”. Áp đúng đề xuất đã hiện. Không đặt ngưỡng p. Không bịa p. Không tự đặt con số cho “đủ tần số” hay “tần số ô nhỏ”. Ghi đây là lựa chọn của chủ nhiệm trên đề xuất phương pháp; 15 nguồn đã chấp nhận không nêu tên kiểm định.
- Mất theo dõi tiến cứu: câu đã hỏi người tiến cứu đã có phim CT nhưng được đánh dấu mất theo dõi có vào mẫu phân tích kết cục không? Chủ nhiệm chọn “Có, giống người hồi cứu”. Áp: người tiến cứu đã có phim CT, dù được đánh dấu mất theo dõi, vẫn vào mẫu phân tích kết cục, giống người hồi cứu. Không có CT thì vẫn loại khỏi nghiên cứu. Hết sỏi vẫn chỉ xác nhận bằng CT.
- Giữ các quy tắc đã chốt. Liệt kê TODO còn lại.

## Ngoài phạm vi

Bịa quy tắc, p, ngưỡng tần số; đóng bước biến; sửa dictionary, SIM, bảng, `library.bib`, protocol; lập dàn ý; mở Phase D/E/F; merge PR #2 hoặc PR #3; sửa repo template; đánh STALE khi protocol chưa đổi.

## Dữ kiện bị khóa

LOCK-VAR `var-v1.5` và LOCK-SIM `sim-v1.6` giữ `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

## Agent

A2 — thiết kế, chọn/loại, khung mẫu. Ghi đo lường và kế hoạch phân tích vào hồ sơ biến vòng mới; chưa ghi dictionary.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng, `library.bib`, protocol không đổi
- Bước biến chưa đóng
