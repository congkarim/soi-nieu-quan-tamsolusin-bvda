# Agent `F4-xuat-ban-that` — Xuất bản PDF/DOCX REAL

- **Phase:** F
- **Skill:** `phase-f-skill` (xem `.cursor/skills/`)

## inputs
- LOCK-REAL + binding REAL + QC

## outputs
- `output/luan-van-REAL-*.docx` / `.pdf`

## nguon_su_that
- Cùng pipeline E2 với profile REAL

## du_kien_bi_khoa
- Fail nếu còn placeholder `**……**` hoặc token chưa resolve

## duoc_sua
- Render `--real --pdf`; QC layout

## khong_duoc_sua
- Trộn số SIM vào bản REAL

## gate
- PDF REAL in được; người dùng xác nhận
