# Plan — C-T3

## Mục tiêu

Sinh CSV SIM từ dictionary đã khóa. Khóa `LOCK-SIM` vì cổng C2/C4 đủ.

## Phạm vi

Script generate, CSV SIM, README sim, `lock_data.py sim`, state, provenance vì `data_version` đổi khi khóa SIM.

## Ngoài phạm vi

Sửa dictionary đã khóa; dữ liệu thật; viết chương; phân tích tỷ lệ như kết quả thật.

## Dữ kiện khóa

`LOCK-VAR` `var-v1.0`. Seed `20261231`, `n_sim=20` theo plan C. Người dùng yêu cầu tiếp tục.

## Phương án đã làm

Sinh CSV từ dictionary khóa. Kiểm schema, nhãn SIM, tái lập. Chạy `lock_data.py sim`. Không phân tích.

## Agent

C2, C4.

## Kiểm tra

`LOCK-SIM` `LOCKED` `sim-v1.0`. `check_state.py` PASS. `stamp_provenance.py --check` PASS (35 files).
