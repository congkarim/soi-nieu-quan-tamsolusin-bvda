# Task hiện tại

## ID

`C-T3`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Sinh dữ liệu mô phỏng từ dictionary đã `LOCK-VAR`. Gắn nhãn SIM. Khóa `LOCK-SIM` nếu skill Phase C cho phép. Không bịa dữ liệu thật. Không viết chương.

## Kết quả

- Fetch `origin/main`: `64a6b3e3b142b0b2ef6bdc3b0162130551d81ded`.
- `LOCK-VAR` giữ `LOCKED` `var-v1.0`.
- CSV: `data/sim/tamsulosin-sim-v1.0.csv`; mọi dòng `nhan_du_lieu=SIM`.
- Seed `20261231`; `n_sim=20` không phải cỡ mẫu nghiên cứu.
- Schema khớp dictionary; CSV tái lập được.
- `LOCK-SIM`: `LOCKED`, version `sim-v1.0`, depends_on `var-v1.0`, sha256 `f5ce3759bb3fb58c96e770cdf529d5c2e286007cf7991651de0de8ea52318259`.
- `LOCK-REAL` vẫn `OPEN`.
- Không phân tích tỷ lệ. Không viết chương.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS (35 files).

## Ngoài phạm vi

- Dữ liệu người bệnh thật.
- Trình bày tỷ lệ SIM như kết quả thật.
- Viết chương.
- `LOCK-REAL`.
- Phase D, E, F.

## Việc tiếp theo

- Phân tích mô tả trên bản SIM nếu người dùng yêu cầu. Không sang Phase D khi chưa có bundle kết quả nếu cổng C yêu cầu.
