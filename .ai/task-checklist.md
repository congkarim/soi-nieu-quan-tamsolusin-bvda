# Checklist — C-T5

- [x] Fetch `origin/main`; xác nhận HEAD `b7ac74f5b23106e288aea6e9bca658fa269dc5cc`
- [x] Chỉ đọc CSV đã LOCK-SIM; checksum khớp
- [x] Dựng ít nhất 15 bảng kết quả hẹp từ biến đã xác nhận
- [x] Tiêu đề bảng ghi kết cục, quần thể, nhãn SIM / mô phỏng và thời điểm
- [x] Có bảng nền, tiêu chuẩn chọn/loại, cỡ sỏi, sỏi đã ra, số ngày, sỏi ra sớm, giảm đau, và với sỏi chưa ra thì đoạn và đổi cỡ
- [x] Tầng lâm sàng chỉ khi dữ liệu khóa hỗ trợ; không kiểm định so sánh; không p-value
- [x] Cập nhật hình để khớp bảng khi cần
- [x] Không viết chương; không trình bày tỷ lệ SIM như kết quả thật
- [x] `check_state.py` + `stamp_provenance.py --check`
- [x] Commit `[C-T5] Bổ sung bảng kết quả mô phỏng`; push `main` không force
