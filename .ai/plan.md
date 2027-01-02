# Plan — A-T47

## Mục tiêu

Viết lại đặt vấn đề và thêm dàn ý tổng quan tài liệu trên dàn ý đề cương vòng mới. Không đóng Phase A.

## Phạm vi

- `docs/protocol/de-cuong-chi-tiet.md`: viết lại mục đặt vấn đề; thêm mục tổng quan tài liệu đánh số trước phần phương pháp; đánh số lại các mục sau.
- `docs/protocol/p1-van-de-pico-muc-tieu.md`: đồng bộ phần vấn đề với đặt vấn đề.
- Cập nhật câu trạng thái ở README protocol và file quản lý.
- Bản sao store protocol.

## Ngoài phạm vi

Đóng Phase A; đổi mục tiêu, tiêu chuẩn, thiết kế, tiêu đề bảng; suy diễn tiêu chuẩn đúng phác đồ cho nhánh tiến cứu; mở khóa; dictionary; SIM; `library.bib`; merge PR #3; repo template; viết chương tổng quan đầy đủ; `stamp_provenance.py --write`.

## Dữ kiện bị khóa

Tên đề tài, hai mục tiêu nguyên văn, thiết kế, mốc 30 viên, mười tiêu đề bảng, Chi-square và Fisher exact. Hồi cứu chỉ nhận người dùng đúng phác đồ. Không thêm tiêu chuẩn đúng phác đồ cho tiến cứu. Khóa cũ vẫn `STALE`.

## Agent

A1 đồng bộ vấn đề. A3 cập nhật dàn ý. Không viết chương Phase D.

## Kiểm tra

- Hai mục tiêu và mười tiêu đề bảng giữ nguyên.
- Không thêm tiêu chuẩn chọn tiến cứu theo phác đồ.
- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Phase A vẫn `DOING`
