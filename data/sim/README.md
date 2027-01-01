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

## LOCK-SIM C-T12 (lịch sử)

- File: `data/sim/tamsulosin-sim-v1.3.csv`
- Dictionary: `var-v1.2`
- Seed: `2026123113`; `n_sim`: `20`
- Chỉ ghi đã ra khi CT xác nhận không còn sỏi niệu quản.

## LOCK-SIM C-T15

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File khóa: `data/sim/tamsulosin-sim-v1.4.csv`
- Dictionary: `var-v1.3`
- Seed mới: `2027010101`
- `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**
- Nhãn `SIM`
- Chỉ ghi đã ra khi CT xác nhận không còn sỏi niệu quản. Dòng đã ra có ngày CT.
- Ngày báo ghi riêng; kết cục phụ lấy ngày CT xác nhận.
- Sinh CT dạng A × B: dài = số lớn hơn, rộng = số nhỏ hơn, đường kính lớn nhất = số lớn hơn. Không lấy trung bình.
- Phân tích dùng đường kính lớn nhất.
- Bên sỏi chỉ trái hoặc phải. Bản thực hành không đưa sỏi hai bên.
- Creatinin µmol/L lúc chọn và ngày CT kết cục. Không đặt ngưỡng suy thận. Khoảng sinh chỉ để thực hành cột.
- Voltaren 100 mg đặt hậu môn, tối đa 2 lần mỗi ngày. Bản thực hành không đưa lần đặt thứ 3.

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 2027010101 --n 20 \
  --out data/sim/tamsulosin-sim-v1.4.csv
```

Giữ nguyên `tamsulosin-sim-v1.0.csv` đến `tamsulosin-sim-v1.3.csv`. Không commit dữ liệu thật. Không phân tích p-value.

## LOCK-SIM C-T16

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File khóa: `data/sim/tamsulosin-sim-v1.5.csv`
- Dictionary: `var-v1.4`
- Seed mới: `2027010105`
- `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**
- Nhãn `SIM`
- Chỉ ghi đã ra khi CT xác nhận không còn sỏi niệu quản. Dòng đã ra có ngày CT.
- Ngày báo ghi riêng; kết cục phụ lấy ngày CT xác nhận.
- Sinh CT dạng A × B: dài = số lớn hơn, rộng = số nhỏ hơn, đường kính lớn nhất = số lớn hơn. Không lấy trung bình.
- Phân tích dùng đường kính lớn nhất.
- Bên sỏi chỉ trái hoặc phải. Bản thực hành không đưa sỏi hai bên.
- Creatinin µmol/L lúc chọn và ngày CT kết cục. Không đặt ngưỡng suy thận. Khoảng sinh chỉ để thực hành cột.
- Voltaren 100 mg đặt hậu môn, tối đa 2 lần mỗi ngày. Bản thực hành không đưa lần đặt thứ 3.

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 2027010105 --n 20 \
  --out data/sim/tamsulosin-sim-v1.5.csv
```

## LOCK-SIM C-T18

- Script: `analysis/scripts/generate_sim_tamsulosin.py`
- File khóa: `data/sim/tamsulosin-sim-v1.6.csv`
- Dictionary: `var-v1.5`
- Seed mới: `2027010118`
- `n_sim`: `20` — **không phải cỡ mẫu nghiên cứu**
- Nhãn `SIM`
- Giữ các quy tắc CT xác nhận đào thải, quy tắc A × B, creatinin và Voltaren như bản khóa trước.
- Thêm biến đoạn sỏi lúc chọn: `doan_chau` hoặc `doan_sat_bang_quang` (đều thuộc nhóm đoạn xa).

```sh
python3 analysis/scripts/generate_sim_tamsulosin.py --seed 2027010118 --n 20 \
  --out data/sim/tamsulosin-sim-v1.6.csv
```
