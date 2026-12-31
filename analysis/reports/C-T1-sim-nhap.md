# C-T1 — Dữ liệu mô phỏng nháp

Ngày: `2026-12-31`.

> **CẢNH BÁO:** Đây là dữ liệu mô phỏng để thực hành trình bày. Không phải dữ liệu người bệnh. Không phải tỷ lệ đào thải thật. Không dùng để kết luận nghiên cứu.

- Dictionary: `data/dictionaries/bien-so-tamsulosin.yaml` (`DRAFT`, chưa `LOCK-VAR`)
- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- CSV: `data/sim/tamsulosin-sim-draft.csv` (gitignore, không commit)
- Seed thực hành tạm: `20261231`
- `n_sim` thực hành tạm: `20` — không phải cỡ mẫu nghiên cứu
- Mỗi dòng: `nhan_du_lieu=SIM`, `ma_nc=SIM-xxx`

C-T1 không chạy phân tích, không ghi tỷ lệ, không ghi p-value, không tạo `results.json`.

`LOCK-SIM` chưa chạy. Người dùng cần xác nhận dictionary, seed và `n_sim` trước khi khóa.
