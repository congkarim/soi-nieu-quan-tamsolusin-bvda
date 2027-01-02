# Plan — A-T48

## Mục tiêu

Sửa đặt vấn đề A-T48 theo góp ý cuối. Giữ dàn ý tổng quan trước phần phương pháp. Không đóng Phase A.

## Phạm vi

- `docs/protocol/de-cuong-chi-tiet.md`: viết lại đặt vấn đề khoảng 450–600 từ; kết bằng tên đề tài và hai mục tiêu đánh số; mỗi mục tiêu chỉ xuất hiện một lần; câu hỏi nghiên cứu không chen giữa tên và mục tiêu.
- `docs/protocol/p1-van-de-pico-muc-tieu.md`: đồng bộ phần vấn đề.
- Cập nhật file quản lý và bản sao store.

## Ngoài phạm vi

Đóng Phase A; đổi lời hai mục tiêu hoặc mười tiêu đề bảng; thêm tiêu chuẩn đúng phác đồ cho tiến cứu; dictionary; SIM; `library.bib`; merge PR #3; repo template; viết chương tổng quan đầy đủ; `stamp_provenance.py --write`.

## Dữ kiện bị khóa

Tên đề tài, hai mục tiêu nguyên văn, thiết kế, mốc đo, mười tiêu đề bảng. Khóa cũ vẫn `STALE`.

## Kiểm tra

- Đặt vấn đề 450–600 từ, 5–6 đoạn.
- Mỗi mục tiêu xuất hiện đúng một lần trong mỗi file.
- Tổng quan vẫn đứng trước phương pháp.
- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
