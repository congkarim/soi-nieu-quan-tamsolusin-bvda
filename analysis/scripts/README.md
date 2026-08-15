# Script phân tích Python

Đặt script tái lập tại đây khi bắt đầu Phase 6 (hoặc pilot sớm hơn nếu task cho phép).  
Mỗi script nên ghi phiên bản package và đường dẫn input/output dẫn xuất (không đọc raw có định danh trong repo).

## Script hiện có

| Script | Mục đích |
| --- | --- |
| `run_pipeline.py` | **WP4 / P8-T10** — derive units, audit mẫu số, inventory `t31`–`t311` |
| `report_ch3_simulated.py` | **P11-T5** — in Bảng 3.1–3.11 từ Excel SIM ra terminal (mặc định không lưu) |
| `check_environment.py` | Smoke-test import package cốt lõi; ghi `analysis/reports/environment-check.json` |
| `descriptive_analysis.py` | Legacy P6-T2 mô tả gộp; ưu tiên `run_pipeline.py` |
| `export_tables_figures.py` | Legacy P6-T3 xuất từ `descriptive_summary.json` |
| `cross_check_summary.py` | Kiểm tra chéo nhất quán nội bộ trên summary JSON (P6-T3) |
