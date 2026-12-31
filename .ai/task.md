# Task hiện tại

## ID

`C-T6`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Làm lại trình bày kết quả mô phỏng vì C-T5 chưa đạt. Dựng bảng đủ dày từ CSV đã `LOCK-SIM`. Chỉ thống kê mô tả. Không kiểm định. Không p-value. Không viết chương.

## Kết quả

- Fetch `origin/main`: `ba9985d32e0984adf355b861cbdc70c5adb7ea26`.
- Nguồn: `data/sim/tamsulosin-sim-v1.0.csv`. Checksum khớp LOCK-SIM. Dictionary `var-v1.0` không đổi.
- Script: `analysis/scripts/analyze_sim_tamsulosin.py`.
- Bundle: `analysis/outputs/sim-v1.0/` gồm 18 bảng `bang-3-1` đến `bang-3-18`.
- Báo cáo: `analysis/reports/C-T6-bang-ket-qua-sim.md`.
- Tiêu đề không gắn SIM; chú thích dưới bảng ghi SIM, n=20 không phải cỡ mẫu nghiên cứu, không kiểm định, không dùng để kết luận.
- Số thập phân dùng dấu phẩy.
- Bảng 3.5 là bảng tuân thủ theo yêu cầu, không phải kết cục. Bảng 3.15 gộp vị trí còn lại và thay đổi đoạn vì hai biến trùng phân bố.
- Không viết chương. Khóa VAR/SIM giữ `LOCKED`. `LOCK-REAL` vẫn `OPEN`.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS.

## Ngoài phạm vi

- Viết chương kết quả.
- Kiểm định so sánh / p-value / khoảng tin cậy so sánh.
- Dữ liệu thật.
- Mở khóa hoặc sửa CSV / dictionary.
- Phase D, E, F.

## Việc tiếp theo

- Phase D chỉ khi người dùng yêu cầu. Không tự mở.
