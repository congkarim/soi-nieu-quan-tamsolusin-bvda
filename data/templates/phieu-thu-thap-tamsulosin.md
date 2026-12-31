# Phiếu thu thập ẩn danh — C-T12

Đây là mẫu nhập liệu, không phải bệnh án người bệnh. Không ghi họ tên, số hồ sơ gốc, số điện thoại, địa chỉ, hay ngày sinh đầy đủ.

Dictionary đã xác nhận quy tắc đo sỏi tại C-T9 và định nghĩa sỏi đã ra chỉ khi CT xác nhận tại C-T12. Không điền số liệu thật vào file Git.

Đơn vị phân tích: người bệnh.

Mã nghiên cứu: `____________`  
Nhãn dữ liệu: `SIM` / `THAT`

## Đối tượng

- Tuổi theo năm tròn (trên 18): `____`
- Giới: nam / nữ
- Sỏi niệu quản đoạn xa: có / không
- CT tiết niệu không cản quang lúc chọn: có / không
- Kích thước CT lúc chọn nguyên bản: `____` (ghi đúng như CT, ví dụ `6` hoặc `6 × 4`)
- Chiều dài lúc chọn (mm): `____` — A × B thì số lớn hơn; một kích thước thì để trống
- Chiều rộng lúc chọn (mm): `____` — A × B thì số nhỏ hơn; một kích thước thì để trống
- Đường kính lớn nhất lúc chọn (mm, dưới 10): `____` — biến phân tích chính
- Không lấy trung bình hai kích thước. Không bịa số khi CT thiếu. Không rõ thì ghi cần xác minh.

## Tiêu chuẩn chọn

- Sỏi niệu quản đoạn xa, cỡ dưới 10 mm trên CT không cản quang: đạt / không
- Tuổi trên 18: đạt / không
- Còn chỉ định điều trị nội khoa, không có chỉ định lấy sỏi: đạt / không
- Dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng: đạt / không
- Điều trị tại Bệnh viện Đa khoa Đông Anh trong 01/2026 đến 08/2027: đạt / không

## Tiêu chuẩn loại

- Có chỉ định lấy sỏi: có / không
- Nhiễm khuẩn tiết niệu, đau không kiểm soát được, hoặc chức năng thận xấu đi: có / không
- Sỏi từ 10 mm trở lên, hoặc không phải sỏi niệu quản đoạn xa: có / không
- Quá mẫn với tamsulosin, tiền sử hạ huyết áp tư thế, hoặc suy gan nặng: có / không

## Can thiệp và thuốc dùng kèm

- Tamsulosin 0,4 mg mỗi ngày: có / không
- Harnal Ocas, một viên mỗi sáng, trước bữa ăn: có / không
- Ngày bắt đầu tamsulosin: `YYYY-MM-DD`
- Dùng thuốc giảm đau khi đau: có / không
- Dùng thuốc hỗ trợ tống sỏi khác: có / không

## Theo dõi và CT kết cục

- Người bệnh báo sỏi ra trước hết 1 tháng: có / không
- Ngày báo sỏi ra, nếu có: `YYYY-MM-DD` — ghi để dừng thuốc; ngày báo không thay CT
- Đã dừng tamsulosin khi báo ra sớm: có / không / không áp dụng
- Nếu báo ra trước 1 tháng: chụp CT tiết niệu không cản quang ngay khi báo
- Nếu chưa báo ra: chụp CT tiết niệu không cản quang ở mốc 1 tháng
- Ngày CT kết cục: `YYYY-MM-DD` hoặc để trống nếu chưa chụp; không bịa ngày CT
- CT tiết niệu không cản quang kết cục không còn sỏi niệu quản: có / không / chưa có CT
- Sỏi đã ra: chỉ ghi đã ra khi CT xác nhận không còn sỏi niệu quản
- Nếu báo ra nhưng không có CT: không ghi đã ra

## Nếu CT còn sỏi

- Vị trí còn lại trên CT tiết niệu không cản quang: đoạn gần / đoạn xa
- Kích thước CT sau theo dõi nguyên bản: `____`
- Chiều dài sau theo dõi (mm): `____` hoặc để trống nếu CT chỉ một kích thước
- Chiều rộng sau theo dõi (mm): `____` hoặc để trống nếu CT chỉ một kích thước
- Đường kính lớn nhất sau theo dõi (mm): `____`

## Kết cục phụ

- Ngày CT xác nhận sỏi đã ra: `YYYY-MM-DD` hoặc không áp dụng
- Số ngày từ lúc bắt đầu dùng thuốc đến ngày CT xác nhận sỏi đã ra: `____` hoặc không áp dụng
- Không lấy ngày báo làm mốc kết cục phụ
