# Plan — A-T7

## Mục tiêu

Mở lại Phase A theo quyết định của chủ nhiệm. Bắt đầu bằng so sánh chủ đề khả thi tại Bệnh viện Đa khoa Đông Anh. Không chốt chủ đề, outcome hoặc tên.

## Phạm vi

- Trạng thái quản lý: `active_phase`, Phase A, task, roadmap, quyết định
- Danh sách so sánh chủ đề để chủ nhiệm chọn

## Ngoài phạm vi

Outcome chính thức; tên chính thức; dàn ý; biến; SIM; bảng; Phase D/E/F; merge PR #2.

## Dữ kiện khóa lúc bắt đầu

- Trước khi mở lại: `active_phase` C; Phase A `DONE` cổng 2026-12-31; Phase B `DONE`; Phase C `DOING`
- LOCK-VAR `var-v1.5`; LOCK-SIM `sim-v1.6`; LOCK-REAL OPEN
- Binding SIM / `sim-v1.6`

## PLAN-FIRST

Phase chính: A. Agent: A1 vấn đề, chưa viết PICO.

Quyết định đã có: chủ nhiệm đồng ý mở lại Phase A và so sánh chủ đề.

Chưa làm: chọn chủ đề; đánh STALE. STALE chỉ khi nội dung Phase A đổi, theo bản đồ phase mục 5 và ADR-026, ADR-029. Mở khóa C là bước sau, chưa được lệnh này cho phép.

## Kiểm tra

- `python3 scripts/check_state.py --dry-run`
- `python3 scripts/stamp_provenance.py --check`
- Protocol, dictionary, CSV, bảng không đổi
