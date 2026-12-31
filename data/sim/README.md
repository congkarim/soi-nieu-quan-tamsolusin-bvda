# Data sim

Dữ liệu trong thư mục này là **mô phỏng**, dùng để hiểu cách trình bày kết quả. Không phải dữ liệu người bệnh thật. Không dùng tỷ lệ trên file SIM làm kết quả nghiên cứu.

## LOCK-SIM C-T3 (lịch sử)

- File: `data/sim/tamsulosin-sim-v1.0.csv`
- Dictionary lúc khóa: `var-v1.0`
- Seed: `20261231`; `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**.
- CSV này chỉ có một số cỡ, không có mô tả A × B.

## LOCK-SIM C-T9

- Script dẫn xuất: `analysis/scripts/dan_xuat_do_soi_sim.py`
- File khóa: `data/sim/tamsulosin-sim-v1.1.csv`
- Dictionary: `data/dictionaries/bien-so-tamsulosin.yaml` (`LOCK-VAR` `var-v1.1`)
- Nguồn số: `tamsulosin-sim-v1.0.csv`. Không sinh lại số ngẫu nhiên. Không bịa cặp A × B.
- Lúc chọn: kích thước CT nguyên bản và đường kính lớn nhất = giá trị hiện có; chiều dài và chiều rộng để trống.
- Seed nguồn: `20261231`; `n_sim`: `20`.

Dẫn xuất:

```sh
python3 analysis/scripts/dan_xuat_do_soi_sim.py \
  --in data/sim/tamsulosin-sim-v1.0.csv \
  --out data/sim/tamsulosin-sim-v1.1.csv
```

CSV mặc định gitignore. File `tamsulosin-sim-v1.0.csv` và `tamsulosin-sim-v1.1.csv` được giữ trong Git vì checksum khóa. Không commit dữ liệu thật.

Không phân tích p-value. Nghiên cứu một nhóm, không kiểm định so sánh.
