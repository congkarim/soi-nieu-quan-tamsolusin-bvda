# Plan — A-T41

## Mục tiêu

Ghi việc chủ nhiệm duyệt bộ biến và mười tiêu đề bảng. Không lập dàn ý. Không đóng Phase A.

## Phạm vi

- Câu trên form: “Duyệt bộ biến và mười tiêu đề bảng”.
- Ghi: chủ nhiệm duyệt phần định nghĩa và cách đo của từng biến, và duyệt mười tiêu đề trình bày đã hiện.
- Không đổi nội dung đã duyệt.
- Bước biến của vòng làm lại chỉ ghi là đã duyệt khi file không còn mục đo lường chờ làm rõ.

## Ngoài phạm vi

Đổi nội dung đã duyệt; bịa quy tắc; lập dàn ý; đóng Phase A; mở phase khác; sửa dictionary, SIM, bảng kết quả, `library.bib`, protocol; đánh STALE khi protocol chưa đổi; merge PR #2 hoặc PR #3; sửa repo template.

## Dữ kiện bị khóa

LOCK-VAR `var-v1.5` và LOCK-SIM `sim-v1.6` giữ `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

## Agent

A2 — thiết kế, chọn/loại, khung mẫu. Ghi việc duyệt vào hồ sơ biến vòng mới; chưa ghi dictionary. A3 chưa mở vì chưa lập dàn ý.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng kết quả, `library.bib`, protocol không đổi
- Mười tiêu đề bảng không đổi
- Phase A vẫn `DOING`; không mở phase khác
