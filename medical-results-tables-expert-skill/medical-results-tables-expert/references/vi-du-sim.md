# Ví dụ bảng SIM đạt quy chuẩn

Mọi số dưới đây là **SIM / mô phỏng** từ `sim-v1.0`, n = 20, không phải cỡ mẫu nghiên cứu, không dùng để kết luận. Đọc file bundle, không chép số từ trang này vào chương.

## Đạt

- `analysis/outputs/sim-v1.0/bang-3-7-soi-da-ra.md` — tỷ lệ toàn mẫu có mẫu số N, KTC 95% Wilson, hàng trong nhóm dùng mẫu số nhóm, không p-value.
- `analysis/outputs/sim-v1.0/bang-3-13-so-ngay-soi-ra.md` — trung vị vì biểu đồ lệch; KTC 95% trung vị chỉ hàng chung; tầng không gắn KTC.
- `analysis/outputs/sim-v1.0/bang-3-15-soi-chua-ra-vi-tri.md` — mẫu số nhóm chưa ra tách khỏi mẫu số toàn bộ.

Caption là dòng `Bảng 3.x. …`, không có `#`.

## Chưa đạt — lấy từ C-T6 để đối chiếu

Các lỗi C-T6 đã nêu khi lập kế hoạch, không lặp lại số ở đây:

- Caption từng là heading `# Bảng…`, Pandoc biến thành Heading.
- Làm tròn phụ thuộc hành vi mặc định, chưa nửa lên.
- Quyết định lệch nằm trong dict cứng, chưa lưu hình từng chuỗi.
- Mẫu số một số chỗ hard-code.
- Token `results.json` thiếu khóa nhận xét.

## Cấm đưa vào bundle đề tài

Ví dụ Fisher, hồi quy, Kaplan–Meier, p-value: xem `fixture-minh-hoa-thiet-ke-khac.md`. Không chạy các phép đó vào `analysis/outputs/sim-v1.0/`.
