# Data sim

Dữ liệu trong thư mục này là **mô phỏng**, dùng để hiểu cách trình bày kết quả. Không phải dữ liệu người bệnh thật. Không dùng tỷ lệ trên file SIM làm kết quả nghiên cứu.

CSV không commit (gitignore).

## Bản thực hành

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File dự kiến: `data/sim/tamsulosin-sim-draft.csv`
- Seed thực hành tạm: `20261231`
- `n_sim` thực hành tạm: `20` — **không phải cỡ mẫu nghiên cứu**. Đề cương không tính cỡ mẫu.
- Mỗi dòng có `nhan_du_lieu=SIM` và `ma_nc` dạng `SIM-xxx`.
- Dictionary: `data/dictionaries/bien-so-tamsulosin.yaml`
- Nếu sỏi đã ra trên bản SIM: để trống CT sau 1 tháng.

Sinh lại:

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 20261231 --n 20 \
  --out data/sim/tamsulosin-sim-draft.csv
```

C-T2 không khóa `LOCK-SIM`. Seed và `n_sim` vẫn chờ xác nhận trước khi khóa SIM.

Không phân tích p-value. Nghiên cứu một nhóm, không kiểm định so sánh.
