# Cây quyết định thống kê cho bảng

Đọc cổng đề tài trước. Cây dưới đây là năng lực skill; cổng đề tài cắt các nhánh chưa mở.

## 1. Khóa và nguồn

- CSV và dictionary phải khớp checksum trong `.ai/state.yaml`.
- Không thêm biến ngoài dictionary. Tầng trình bày phải ghi rõ không phải biến khóa mới.

## 2. Loại biến

- Định tính / nhị phân: n, n/N, %.
- Định lượng: chọn tóm tắt theo phân bố.

## 3. Phân bố định lượng

Lưu histogram vào bundle. Quy tắc vận hành trên đề tài này, đối chiếu hình:

- n ≤ 8 → trung vị.
- |hệ số lệch mẫu| ≥ 0,5 → trung vị.
- |TB − trung vị| / ĐLC ≥ 0,25 → trung vị.
- Histogram từ hai đỉnh chặt trở lên, khi n > 8 → trung vị.
- Còn lại → TB ± ĐLC.

Protocol đã khóa: dùng trung vị khi biểu đồ lệch; nếu không thì TB ± ĐLC. Quy tắc số chỉ để ghi lại được quyết định, không thay việc đọc hình.

## 4. Mẫu số và thiếu

- Tỷ lệ: k / n thực của hàng đó.
- Không hard-code N nếu n thực khác.
- Ô không áp dụng: `—`.

## 5. KTC 95%

Chỉ khi chủ nhiệm / protocol cho phép ước lượng một nhóm:

- Một tỷ lệ: Wilson, phù hợp n nhỏ.
- Một trung vị: khoảng nhị thức theo thống kê thứ tự.
- Không dùng hai KTC chồng nhau để kết luận khác biệt tầng.

## 6. Kiểm định, hồi quy, Kaplan–Meier

Chỉ khi kế hoạch thống kê của đề tài đó mở. Một nhóm mô tả: dừng ở bước 5.

## 7. Làm tròn và trình bày

Một chữ số thập phân, nửa lên. Dấu phẩy. Caption không phải heading.
