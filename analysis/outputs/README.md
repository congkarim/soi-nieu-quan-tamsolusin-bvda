# Outputs phân tích

Mỗi lần chạy analyze ghi vào:

```text
analysis/outputs/<data_version>/
  results.json      # values + tables map
  bang-*.md         # bảng Markdown để {{TABLE:…}}
```

`data_version` phải khớp `manuscript_binding.data_version` trong `.ai/state.yaml`.

Bundle hiện tại: `analysis/outputs/sim-v1.2/` — toàn bộ số, bảng và hình là **SIM / mô phỏng**. Bundle C-T11 có 19 bảng `bang-3-1` đến `bang-3-19`, hình `hinh-3-1` đến `hinh-3-10`, và hình phân phối `hinh-phan-bo-*.png` dùng chọn TB ± ĐLC hay trung vị. Bảng 3.19 mô tả chiều dài và chiều rộng CT. Phân tích cỡ sỏi dùng đường kính lớn nhất. Không phải kết quả nghiên cứu thật. Bundle `sim-v1.0` và `sim-v1.1` giữ làm lịch sử.

Thư mục này gitignore nội dung chạy (giữ README). Khi đề tài cần commit bundle đã QC, stage có chủ đích từng file.
