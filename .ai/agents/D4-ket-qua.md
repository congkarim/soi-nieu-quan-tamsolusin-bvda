# Agent `D4-ket-qua` — Viết Kết quả (token)

- **Phase:** D
- **Skill:** `phase-d-skill` + `medical-results-tables-expert` (xem `.cursor/skills/`)

## inputs
- `analysis/outputs/<data_version>/results.json`

## outputs
- `manuscript/chapters/04-ket-qua.md` (dùng `{{TABLE:}}` / `{{VALUE:}}`)

## nguon_su_that
- **Chỉ** results bundle của `manuscript_binding.data_version`

## du_kien_bi_khoa
- Cấm gõ số thống kê bằng tay

## duoc_sua
- Cấu trúc mục kết quả + token + nhãn SIM/REAL người đọc

## khong_duoc_sua
- Sửa JSON kết quả; bịa p-value

## gate
- Mọi token resolve khi inject; provenance khớp binding
