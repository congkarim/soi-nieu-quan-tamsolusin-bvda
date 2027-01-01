# Plan — A-T8

## Mục tiêu

Ghi chủ đề chủ nhiệm đã chọn. Lập phương án kết cục chính và phụ. Chưa chốt tên, chưa chốt outcome.

## Phạm vi

- Trạng thái quản lý Phase A
- Báo cáo phương án kết cục để chủ nhiệm chọn

## Ngoài phạm vi

Chốt tên; lập dàn ý; sửa protocol, dictionary, SIM, bảng; mở Phase D/E/F; merge PR #2.

## Dữ kiện lúc bắt đầu

- `active_phase` A; Phase A `DOING`
- Chủ đề đã chọn: sỏi niệu quản và điều trị nội khoa hỗ trợ đào thải
- LOCK-VAR `var-v1.5`; LOCK-SIM `sim-v1.6`; chưa STALE
- Chưa có quyết định tiến cứu hay hồi cứu

## PLAN-FIRST

Phase chính: A. Agent: A1. Chưa viết PICO mới.

Kết cục cũ chỉ đưa vào để so sánh. Không sửa file protocol trong lượt này, nên chưa đánh STALE.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Protocol, dictionary, CSV, bảng không đổi
