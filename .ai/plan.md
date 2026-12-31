# Plan — C-T1

## Mục tiêu

Mở Phase C. Lập từ điển biến nháp từ protocol đã xác nhận. Khởi động dữ liệu mô phỏng thực hành trình bày. Không khóa khi người dùng chưa xác nhận.

## Phạm vi

Dictionary YAML, codebook, phiếu thu thập ẩn danh, script sinh SIM, README sim, cập nhật state và file quản lý `.ai/`.

## Ngoài phạm vi

Khóa LOCK-VAR / LOCK-SIM; viết chương; phân tích kết quả; dữ liệu thật; p-value; bịa biến ngoài protocol.

## Dữ kiện khóa

PICO, thiết kế, tiêu chuẩn chọn/loại, can thiệp, kết cục, kế hoạch thống kê mô tả. Khóa dữ liệu `OPEN`.

## Phương án đã làm

Chỉ đưa vào dictionary biến suy ra từ protocol. Các biến lâm sàng chưa xác nhận để ngoài danh sách. SIM dùng seed và `n_sim` thực hành tạm, gắn `nhan_du_lieu=SIM`. CSV gitignore. Không chạy `lock_data.py`.

## Agent

C1, C2. Chưa dùng C3 / C4.

## Kiểm tra

`check_state.py` PASS. `stamp_provenance.py --check` PASS (35 files). Cột CSV khớp dictionary. Khóa vẫn `OPEN`.
