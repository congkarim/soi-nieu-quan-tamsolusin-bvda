# Outputs phân tích

Mỗi lần chạy analyze ghi vào:

```text
analysis/outputs/<data_version>/
  results.json      # values + tables map
  bang-*.md         # bảng Markdown để {{TABLE:…}}
```

`data_version` phải khớp `manuscript_binding.data_version` trong `.ai/state.yaml`.

Bundle hiện tại: `analysis/outputs/sim-v1.3/` — toàn bộ số, bảng và hình là **SIM / mô phỏng**. Bundle C-T12 có 19 bảng `bang-3-1` đến `bang-3-19`, bộ gọn `bang-lv-1` đến `bang-lv-7`, hình `hinh-3-1` đến `hinh-3-10`, và hình phân phối `hinh-phan-bo-*.png`. Sỏi đã ra chỉ khi CT xác nhận. Phân tích cỡ sỏi dùng đường kính lớn nhất. Không phải kết quả nghiên cứu thật. Bundle `sim-v1.0`, `sim-v1.1` và `sim-v1.2` giữ làm lịch sử.

Thư mục này gitignore nội dung chạy (giữ README). Khi đề tài cần commit bundle đã QC, stage có chủ đích từng file.
