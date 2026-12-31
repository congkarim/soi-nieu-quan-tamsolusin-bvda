# Data sim

Dữ liệu trong thư mục này là **mô phỏng**, dùng để hiểu cách trình bày kết quả. Không phải dữ liệu người bệnh thật. Không dùng tỷ lệ trên file SIM làm kết quả nghiên cứu.

## LOCK-SIM C-T3 (lịch sử)

- File: `data/sim/tamsulosin-sim-v1.0.csv`
- Seed: `20261231`; `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**.
- CSV này chỉ có một số cỡ, không có mô tả A × B.

## LOCK-SIM C-T9 (lịch sử)

- File: `data/sim/tamsulosin-sim-v1.1.csv`
- Dẫn xuất từ `sim-v1.0`; dài và rộng để trống vì không có A × B.
- Seed nguồn: `20261231`; `n_sim`: `20`.

## LOCK-SIM C-T10 (lịch sử)

- File: `data/sim/tamsulosin-sim-v1.2.csv`
- Dictionary: `var-v1.1`
- Seed: `2026123110`; `n_sim`: `20`

## LOCK-SIM C-T12

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File khóa: `data/sim/tamsulosin-sim-v1.3.csv`
- Dictionary: `var-v1.2`
- Seed mới: `2026123113`
- `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**
- Nhãn `SIM`
- Chỉ ghi đã ra khi CT xác nhận không còn sỏi niệu quản. Dòng đã ra có ngày CT.
- Ngày báo ghi riêng; kết cục phụ lấy ngày CT xác nhận.
- Sinh CT dạng A × B: dài = số lớn hơn, rộng = số nhỏ hơn, đường kính lớn nhất = số lớn hơn. Không lấy trung bình.
- Phân tích dùng đường kính lớn nhất.

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 2026123113 --n 20 \
  --out data/sim/tamsulosin-sim-v1.3.csv
```

Giữ nguyên `tamsulosin-sim-v1.0.csv`, `tamsulosin-sim-v1.1.csv` và `tamsulosin-sim-v1.2.csv`. Không commit dữ liệu thật. Không phân tích p-value.
