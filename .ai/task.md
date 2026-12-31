# Task hiện tại

## ID

`C-T4`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Phân tích mô tả trên CSV đã `LOCK-SIM`. Lập bảng và hình như dàn kết quả. Mọi số gắn nhãn SIM / mô phỏng. Không kiểm định so sánh. Không p-value. Không viết chương.

## Kết quả

- Fetch `origin/main`: `804a52e13b12c6a4c2b0a20a1d63f745dad91422`.
- Nguồn: `data/sim/tamsulosin-sim-v1.0.csv`, seed `20261231`, `n_sim=20`.
- Script: `analysis/scripts/analyze_sim_tamsulosin.py`.
- Bundle: `analysis/outputs/sim-v1.0/` gồm `results.json`, `bang-3-1` đến `bang-3-4`, hình `hinh-3-1` đến `hinh-3-8`.
- Báo cáo: `analysis/reports/C-T4-phan-tich-mo-ta-sim.md`.
- Mọi bảng, hình và số là SIM / mô phỏng. Không phải kết quả nghiên cứu thật.
- Không viết chương. Khóa VAR/SIM giữ `LOCKED`. `LOCK-REAL` vẫn `OPEN`.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS (35 files).

## Ngoài phạm vi

- Viết chương kết quả.
- Kiểm định so sánh / p-value.
- Dữ liệu thật.
- Phase D, E, F.

## Việc tiếp theo

- Phase D chỉ khi người dùng yêu cầu. Không tự mở.
