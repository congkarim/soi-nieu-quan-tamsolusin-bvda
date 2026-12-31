# Data sim

Dữ liệu trong thư mục này là **mô phỏng**, dùng để hiểu cách trình bày kết quả. Không phải dữ liệu người bệnh thật. Không dùng tỷ lệ trên file SIM làm kết quả nghiên cứu.

CSV không commit (gitignore).

## Bản nháp C-T1

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File dự kiến: `data/sim/tamsulosin-sim-draft.csv`
- Seed thực hành tạm: `20261231`
- `n_sim` thực hành tạm: `20` — **không phải cỡ mẫu nghiên cứu**. Đề cương không tính cỡ mẫu.
- Mỗi dòng có `nhan_du_lieu=SIM` và `ma_nc` dạng `SIM-xxx`.
- Dictionary: `data/dictionaries/bien-so-tamsulosin.yaml` (chưa `LOCK-VAR`)

Sinh lại:

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 20261231 --n 20 \
  --out data/sim/tamsulosin-sim-draft.csv
```

`LOCK-VAR` và `LOCK-SIM` chưa chạy. Người dùng cần xác nhận dictionary, seed và `n_sim` trước khi khóa.

Không phân tích p-value. Nghiên cứu một nhóm, không kiểm định so sánh.
