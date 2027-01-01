# Script phân tích Python

Đặt script tái lập tại đây khi bắt đầu Phase C (biến số & dữ liệu).  
Mỗi script nên ghi phiên bản package và đường dẫn input/output dẫn xuất (không đọc raw có định danh trong repo).

## Script khung (template)

| Script | Mục đích |
| --- | --- |
| `check_environment.py` | Smoke-test import package cốt lõi; ghi `analysis/reports/environment-check.json` |
| `generate_sim_template.py` | Mẫu sinh CSV mô phỏng (đổi tên theo đề tài) |
| `analyze_sim_template.py` | Mẫu phân tích SIM → `results.json` + bảng Markdown theo `data_version` |

## Script đề tài

| Script | Mục đích |
| --- | --- |
| `generate_sim_tamsulosin.py` | Sinh CSV SIM thực hành theo dictionary đã xác nhận; không phân tích; không p-value |
| `dan_xuat_do_soi_sim.py` | Dẫn xuất CSV `sim-v1.1` từ `sim-v1.0` theo quy tắc đo sỏi; không bịa A × B |
| `analyze_sim_tamsulosin.py` | Phân tích mô tả CSV đã LOCK-SIM → `analysis/outputs/<data_version>/` |
| `stats_mo_ta.py` | Làm tròn nửa lên; KTC 95% Wilson; KTC 95% trung vị theo thống kê thứ tự |

Kiểm bảng: `python3 scripts/check_results_tables.py`. Không thay `check_state.py`.

`LOCK-SIM` `sim-v1.2` đã khóa. Bundle mô tả SIM nằm tại `analysis/outputs/sim-v1.2/`. C-T11 xuất 19 bảng, gồm Bảng 3.19 mô tả chiều dài và chiều rộng CT. Phân tích cỡ sỏi dùng đường kính lớn nhất. Mọi số là mô phỏng. Giữ bundle `sim-v1.0` và `sim-v1.1` làm lịch sử.
