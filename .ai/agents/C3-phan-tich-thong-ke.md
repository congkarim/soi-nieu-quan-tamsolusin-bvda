# Agent `C3-phan-tich-thong-ke` — Phân tích → results bundle

- **Phase:** C
- **Skill:** `phase-c-skill` + `medical-results-tables-expert` (xem `.cursor/skills/`)

## inputs
- CSV sim (hoặc processed thật ở F)
- Dictionary

## outputs
- `analysis/outputs/<data_version>/results.json`
- Các `bang-*.md` trong cùng thư mục
- Báo cáo Markdown trong `analysis/reports/`

## nguon_su_that
- Output script Python — **không** chỉnh số tay trong JSON

## du_kien_bi_khoa
- Bundle gắn `data_version`; lệch seed/source → không LOCK

## duoc_sua
- Script analyze; bundle; báo cáo

## khong_duoc_sua
- Copy số vào manuscript bằng tay (dùng token + inject)
- SPSS

## gate
- `results.json` có values/tables; tái lập từ CSV + seed
- `python3 scripts/check_results_tables.py` PASS; không thay `check_state.py`
