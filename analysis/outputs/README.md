# Outputs phân tích

Mỗi lần chạy analyze ghi vào:

```text
analysis/outputs/<data_version>/
  results.json      # values + tables map
  bang-*.md         # bảng Markdown để {{TABLE:…}}
```

`data_version` phải khớp `manuscript_binding.data_version` trong `.ai/state.yaml`.

Bundle hiện tại: `analysis/outputs/sim-v1.0/` — toàn bộ số, bảng và hình là **SIM / mô phỏng**. Bundle C-T5 có 17 bảng hẹp `bang-3-1` đến `bang-3-17` và hình `hinh-3-1` đến `hinh-3-10`. Không phải kết quả nghiên cứu thật.

Thư mục này gitignore nội dung chạy (giữ README). Khi đề tài cần commit bundle đã QC, stage có chủ đích từng file.
