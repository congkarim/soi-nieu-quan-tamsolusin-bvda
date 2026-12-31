# Script phân tích Python

Đặt script tái lập tại đây khi bắt đầu Phase C (biến số & dữ liệu).  
Mỗi script nên ghi phiên bản package và đường dẫn input/output dẫn xuất (không đọc raw có định danh trong repo).

## Script khung (template)

| Script | Mục đích |
| --- | --- |
| `check_environment.py` | Smoke-test import package cốt lõi; ghi `analysis/reports/environment-check.json` |
| `generate_sim_template.py` | Mẫu sinh CSV mô phỏng (đổi tên theo đề tài) |
| `analyze_sim_template.py` | Mẫu phân tích SIM → `results.json` + bảng Markdown theo `data_version` |

## Script đề tài C-T1

| Script | Mục đích |
| --- | --- |
| `generate_sim_tamsulosin.py` | Sinh CSV SIM thực hành theo dictionary nháp; không phân tích; không p-value |

Chưa khóa `LOCK-VAR` / `LOCK-SIM`. Chưa chạy phân tích và chưa tạo bundle `analysis/outputs/<data_version>/`.
