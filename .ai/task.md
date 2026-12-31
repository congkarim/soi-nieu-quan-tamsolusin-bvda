# Task hiện tại

## ID

`C-T5`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Dựng lại trình bày kết quả mô phỏng từ CSV đã `LOCK-SIM`. Ít nhất 15 bảng kết quả hẹp, tiêu đề ghi kết cục, quần thể, nhãn dữ liệu và thời điểm. Mọi số gắn nhãn SIM / mô phỏng. Không kiểm định so sánh. Không p-value. Không viết chương.

## Kết quả

- Fetch `origin/main`: `b7ac74f5b23106e288aea6e9bca658fa269dc5cc`.
- Nguồn: `data/sim/tamsulosin-sim-v1.0.csv`, seed `20261231`, `n_sim=20`. Checksum khớp LOCK-SIM.
- Script: `analysis/scripts/analyze_sim_tamsulosin.py`.
- Bundle: `analysis/outputs/sim-v1.0/` gồm 17 bảng `bang-3-1` đến `bang-3-17` và 10 hình.
- Báo cáo: `analysis/reports/C-T5-bang-ket-qua-sim.md`.
- Tầng tuổi, cỡ sỏi, giới và số ngày chỉ khi dữ liệu khóa có đủ dòng. Bảng tầng là đếm mô tả, không so sánh.
- Mọi bảng, hình và số là SIM / mô phỏng. Không phải kết quả nghiên cứu thật.
- Không viết chương. Khóa VAR/SIM giữ `LOCKED`. `LOCK-REAL` vẫn `OPEN`.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS.

## Ngoài phạm vi

- Viết chương kết quả.
- Kiểm định so sánh / p-value.
- Dữ liệu thật.
- Sửa CSV hoặc dictionary đã khóa.
- Phase D, E, F.

## Việc tiếp theo

- Phase D chỉ khi người dùng yêu cầu. Không tự mở.
