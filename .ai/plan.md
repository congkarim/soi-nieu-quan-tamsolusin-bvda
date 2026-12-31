# Plan — C-T4

## Mục tiêu

Phân tích mô tả bản SIM đã khóa. Xuất bảng và hình có nhãn SIM.

## Phạm vi

Script analyze, bundle `analysis/outputs/sim-v1.0/`, báo cáo `analysis/reports/`, file quản lý `.ai/`.

## Ngoài phạm vi

Viết chương; p-value; dữ liệu thật; sửa CSV/dictionary đã khóa.

## Dữ kiện khóa

LOCK-VAR `var-v1.0`. LOCK-SIM `sim-v1.0`, n=20, seed 20261231. Kế hoạch thống kê mô tả đã xác nhận.

## Agent

C3.

## Kiểm tra

Checksum CSV khớp LOCK-SIM. `results.json` có values/tables. Hình có tiêu đề SIM. `check_state.py` PASS. Provenance PASS.
