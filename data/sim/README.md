# Data sim

Dữ liệu trong thư mục này là **mô phỏng**, dùng để hiểu cách trình bày kết quả. Không phải dữ liệu người bệnh thật. Không dùng tỷ lệ trên file SIM làm kết quả nghiên cứu.

## LOCK-SIM C-T3

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File khóa: `data/sim/tamsulosin-sim-v1.0.csv`
- Dictionary: `data/dictionaries/bien-so-tamsulosin.yaml` (`LOCK-VAR` `var-v1.0`)
- Seed: `20261231` (tham số plan C; người dùng yêu cầu tiếp tục)
- `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**. Đề cương không tính cỡ mẫu.
- Mỗi dòng có `nhan_du_lieu=SIM` và `ma_nc` dạng `SIM-xxx`.
- Nếu sỏi đã ra: để trống CT sau 1 tháng.

Sinh lại:

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 20261231 --n 20 \
  --out data/sim/tamsulosin-sim-v1.0.csv
```

CSV mặc định gitignore. File `tamsulosin-sim-v1.0.csv` được giữ trong Git vì là nguồn `LOCK-SIM`. Không commit dữ liệu thật.

Không phân tích p-value. Nghiên cứu một nhóm, không kiểm định so sánh.
