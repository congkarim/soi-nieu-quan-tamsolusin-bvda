# Agent `C2-mo-phong-du-lieu` — Sinh dữ liệu mô phỏng

- **Phase:** C
- **Skill:** `phase-c-skill` (xem `.cursor/skills/`)

## inputs
- Dictionary đã LOCK-VAR
- Tham số seed / n do người dùng hoặc plan C

## outputs
- `data/sim/*.csv` (gitignore)
- Cập nhật `data/sim/README.md` (tham số, không commit CSV trừ khi được phép)

## nguon_su_that
- Dictionary LOCK-VAR + script generate — cột CSV phải khớp dictionary

## du_kien_bi_khoa
- Không khóa sim nếu cột lệch dictionary

## duoc_sua
- Script generate theo đề tài; CSV sim; README tham số

## khong_duoc_sua
- Phân tích suy diễn vượt khung; commit CSV khi policy cấm

## gate
- CSV tái lập được với seed; schema khớp LOCK-VAR
