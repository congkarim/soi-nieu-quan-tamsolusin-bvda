# Agent `F1-tiep-nhan-du-lieu-that` — Tiếp nhận data thật

- **Phase:** F
- **Skill:** `phase-f-skill` (xem `.cursor/skills/`)

## inputs
- Dictionary LOCK-VAR
- File data thật (ngoài Git nếu có PII)

## outputs
- `data/raw/` hoặc quy trình ẩn danh → `data/processed/`
- Nhật ký tiếp nhận trong docs/protocol hoặc analysis/reports

## nguon_su_that
- File người dùng gửi + quy tắc ADR-005

## du_kien_bi_khoa
- Không commit PII

## duoc_sua
- Tiếp nhận, ẩn danh, kiểm schema vs dictionary

## khong_duoc_sua
- Đổi khung phương pháp; bịa dòng thiếu

## gate
- Schema khớp; sẵn sàng analyze thật
