# Plan — A-T43

## Mục tiêu

Ghi hai mục tiêu nguyên văn, viết lại đặt vấn đề, và ghi hai quy tắc chủ nhiệm vừa duyệt. Không lập dàn ý. Không đóng Phase A.

## Phạm vi

- Cập nhật `docs/protocol/p1-van-de-pico-muc-tieu.md`, `docs/protocol/p2-thiet-ke-chon-mau.md`, `docs/protocol/de-cuong-chi-tiet.md`.
- Ghi hai quy tắc đo vào hồ sơ biến khi câu đo cũ không còn khớp.
- Không đổi tiêu đề bảng đã duyệt.
- Khóa cũ đã `STALE`. Giữ `STALE`. Không mở khóa.

## Ngoài phạm vi

Dàn ý; chốt điểm chủ nhiệm chưa duyệt; sửa dictionary, SIM, bảng kết quả, `library.bib`; mở khóa; SIM mới; đóng Phase A; mở phase khác; merge PR #3; sửa repo template; `stamp_provenance.py --write`.

## Dữ kiện bị khóa

Tên đề tài, thiết kế, kết cục đã khóa, ba so sánh, Chi-square và Fisher exact, mười tiêu đề bảng. LOCK-VAR `var-v1.5` và LOCK-SIM `sim-v1.6` đang `STALE`.

## Agent

A1 cho vấn đề và mục tiêu. A2 cho mốc chọn phim và kết cục lấy sỏi. A3 chưa mở vì chưa lập dàn ý.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng kết quả, `library.bib` không đổi
- Phase A vẫn `DOING`
