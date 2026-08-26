# Outputs phân tích

Mỗi lần chạy analyze ghi vào:

```text
analysis/outputs/<data_version>/
  results.json      # values + tables map
  bang-*.md         # bảng Markdown để {{TABLE:…}}
```

`data_version` phải khớp `manuscript_binding.data_version` trong `.ai/state.yaml`.

Thư mục này gitignore nội dung chạy (giữ README). Khi đề tài cần commit bundle đã QC, stage có chủ đích từng file.
