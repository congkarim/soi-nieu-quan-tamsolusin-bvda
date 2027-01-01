# Plan — A-T42

## Mục tiêu

Cập nhật protocol vòng mới từ nội dung đã duyệt. Không lập dàn ý. Không đóng Phase A.

## Phạm vi

- Nguồn: `docs/bien-phan-tich-trinh-bay-vong-moi.md`, quyết định vòng mới trong `.ai/decisions.md`, và hồ sơ vòng mới về chủ đề, kết cục, tên, tài liệu.
- Cập nhật `docs/protocol/p1-van-de-pico-muc-tieu.md`, `docs/protocol/p2-thiet-ke-chon-mau.md`, `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/README.md`.
- Giữ tên đã khóa.
- Không lấy thiết kế cũ làm mặc định nếu vòng mới đã thay.
- Nếu nội dung khóa cũ không còn khớp: đánh `STALE` theo ADR-029 và bản đồ phase. Không tự mở khóa.

## Ngoài phạm vi

Dàn ý mới; bịa nội dung; sửa dictionary, SIM, bảng kết quả, `library.bib`; mở khóa; SIM mới; số liệu thật; đóng Phase A; mở phase khác; merge PR #3; sửa repo template; `stamp_provenance.py --write`.

## Dữ kiện bị khóa

Trước khi sửa, LOCK-VAR `var-v1.5` và LOCK-SIM `sim-v1.6` đang `LOCKED` trên dictionary và CSV cũ. Protocol vòng mới đổi nội dung Phase A. Sau khi sửa, khóa cũ không còn khớp nội dung mới nên đánh `STALE`. Không mở khóa.

## Agent

A1 cho vấn đề, PICO, mục tiêu. A2 cho thiết kế, chọn mẫu, kết cục. A3 chưa mở vì chưa lập dàn ý.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Dictionary, CSV, bảng kết quả, `library.bib` không đổi
- Phase A vẫn `DOING`
