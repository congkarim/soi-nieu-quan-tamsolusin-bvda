# Codebook biến số — C-T12

Trạng thái: `CONFIRMED`. Chủ nhiệm xác nhận quy tắc đo sỏi ngày `2026-12-31`. Chủ nhiệm chốt định nghĩa sỏi đã ra chỉ khi CT xác nhận ngày `2026-12-31`. Giữ biến C-T9 còn dùng được. Thêm `ngay_bao_soi_ra`.

Nguồn: `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/p1-van-de-pico-muc-tieu.md`, `docs/protocol/p2-thiet-ke-chon-mau.md` mục 5 và 8a, ADR-034, ADR-035. File máy đọc: `data/dictionaries/bien-so-tamsulosin.yaml`.

Không dùng codebook này làm số liệu nghiên cứu. Không có dòng người bệnh trong file này.

## 1. Phạm vi

Bộ biến phục vụ mô tả trên một nhóm người bệnh sỏi niệu quản đoạn xa dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.

Đơn vị phân tích: người bệnh.

Không có nhóm so sánh. Không kiểm định so sánh. Không ghi mức ý nghĩa hay p-value.

Đề cương không tính cỡ mẫu. Codebook không ghi số cỡ mẫu nghiên cứu.

## 2. Quy tắc đo sỏi đã xác nhận

- Ghi kích thước CT nguyên bản, chiều dài mm, chiều rộng mm, đường kính lớn nhất mm.
- CT dạng A × B: chiều dài = số lớn hơn; chiều rộng = số nhỏ hơn; đường kính lớn nhất = số lớn hơn.
- CT chỉ một kích thước: đường kính lớn nhất = số đó; chiều còn lại để trống; không suy diễn.
- Không lấy trung bình hai kích thước. Không bịa số khi CT thiếu. Không rõ thì đánh dấu cần xác minh, không đoán.
- Đường kính lớn nhất là biến phân tích chính. `co_soi_luc_chon_mm` và `co_soi_sau_theo_doi_mm` giữ để bảng cũ còn dùng được; giá trị bằng đường kính lớn nhất tương ứng.
- Giữ dữ liệu CT gốc để đối chiếu.

## 3. Biến

| Tên biến | Nhãn | Kiểu | Quy tắc đã xác nhận |
| --- | --- | --- | --- |
| `ma_nc` | Mã nghiên cứu ẩn danh | chuỗi | Không dùng số hồ sơ gốc |
| `nhan_du_lieu` | `SIM` hoặc `THAT` | phân loại | R10: hiện dùng dữ liệu mô phỏng |
| `tuoi_nam` | Tuổi theo năm tròn | số nguyên | Trên 18; năm tròn |
| `gioi` | Giới | `nam` / `nu` | Mã đã xác nhận |
| `soi_nq_doan_xa` | Sỏi niệu quản đoạn xa lúc chọn | 0/1 | Đối tượng đã xác nhận |
| `kich_thuoc_ct_luc_chon_nguyen_ban` | Kích thước CT lúc chọn nguyên bản | chuỗi | Giữ nguyên văn để đối chiếu |
| `chieu_dai_soi_luc_chon_mm` | Chiều dài sỏi lúc chọn, mm | số | A × B thì số lớn hơn; một kích thước thì trống |
| `chieu_rong_soi_luc_chon_mm` | Chiều rộng sỏi lúc chọn, mm | số | A × B thì số nhỏ hơn; một kích thước thì trống |
| `duong_kinh_lon_nhat_luc_chon_mm` | Đường kính lớn nhất lúc chọn, mm | số | Biến phân tích chính; dưới 10 mm |
| `co_soi_luc_chon_mm` | Ánh xạ đường kính lớn nhất lúc chọn | số | Bằng `duong_kinh_lon_nhat_luc_chon_mm` |
| `ct_khong_can_quang_luc_chon` | CT không cản quang lúc chọn | 0/1 | Cách lấy cỡ sỏi |
| `tc_chon_*` | Năm tiêu chuẩn chọn | 0/1 | PICO mục 4 |
| `tc_loai_*` | Bốn nhóm tiêu chuẩn loại | 0/1 | PICO mục 4 |
| `dung_tamsulosin_0_4mg` | Tamsulosin 0,4 mg mỗi ngày | 0/1 | Can thiệp đã xác nhận |
| `harnal_ocas_sang_truoc_an` | Harnal Ocas, một viên mỗi sáng trước ăn | 0/1 | Cách dùng đã xác nhận |
| `dung_giam_dau_khi_dau` | Giảm đau khi đau | 0/1 | Không thêm tên thuốc |
| `dung_thuoc_ho_tro_tong_soi_khac` | Thuốc hỗ trợ tống sỏi khác | 0/1 | Protocol: không dùng |
| `ngay_bat_dau_tamsulosin` | Ngày bắt đầu thuốc | ngày | Mốc cho kết cục phụ |
| `soi_ra_truoc_het_1_thang` | Người bệnh báo sỏi ra trước hết 1 tháng | 0/1 | Chỉ để dừng thuốc và chỉ định CT ngay khi báo |
| `ngay_bao_soi_ra` | Ngày người bệnh báo sỏi ra | ngày | Ghi để dừng thuốc; không thay CT; không làm mốc kết cục phụ |
| `ngay_soi_ra` | Ngày CT xác nhận sỏi đã ra | ngày | Bằng ngày CT kết cục khi đã ra; không lấy ngày báo |
| `da_dung_tamsulosin_khi_soi_ra` | Dừng tamsulosin khi báo ra sớm | 0/1 | Xử trí đã xác nhận |
| `ngay_ct_sau_1_thang` | Ngày CT kết cục | ngày | Báo ra trước 1 tháng: CT ngay khi báo; chưa báo ra: CT mốc 1 tháng. Tên cột giữ nguyên |
| `ct_sau_1_thang_khong_con_soi_nq` | CT kết cục không còn sỏi niệu quản | 0/1 | Để trống nếu chưa có CT |
| `soi_da_ra` | Sỏi đã ra | 0/1 | Chỉ =1 khi CT xác nhận không còn sỏi niệu quản |
| `vi_tri_soi_con_lai` | Đoạn gần / đoạn xa nếu CT còn sỏi | phân loại | CT không cản quang |
| `kich_thuoc_ct_sau_theo_doi_nguyen_ban` | Kích thước CT sau theo dõi nguyên bản | chuỗi | Để trống nếu sỏi đã ra |
| `chieu_dai_soi_sau_theo_doi_mm` | Chiều dài sau theo dõi, mm | số | Cùng quy tắc A × B / một kích thước |
| `chieu_rong_soi_sau_theo_doi_mm` | Chiều rộng sau theo dõi, mm | số | Cùng quy tắc A × B / một kích thước |
| `duong_kinh_lon_nhat_sau_theo_doi_mm` | Đường kính lớn nhất sau theo dõi, mm | số | Biến phân tích cỡ khi chưa ra |
| `co_soi_sau_theo_doi_mm` | Ánh xạ đường kính lớn nhất sau theo dõi | số | Bằng đường kính lớn nhất khi có CT |
| `thay_doi_doan` | Đổi đoạn nếu chưa ra | phân loại | Dẫn xuất |
| `thay_doi_co_mm` | Đổi đường kính lớn nhất nếu chưa ra, mm | số | Dẫn xuất |
| `so_ngay_den_khi_soi_ra` | Số ngày đến ngày CT xác nhận sỏi đã ra | số nguyên | Kết cục phụ; không lấy ngày báo |

## 4. Kết cục

- Chỉ công nhận sỏi đã ra khi CT tiết niệu không cản quang không còn sỏi niệu quản.
- Người báo sỏi ra trước 1 tháng: chụp CT ngay khi báo. Ghi `ngay_bao_soi_ra` để dừng thuốc.
- Người chưa báo ra: chụp CT ở mốc 1 tháng.
- Người báo ra nhưng không có CT: `soi_da_ra=0`. Không bịa CT.
- CT còn sỏi: phân loại đoạn gần / đoạn xa và ghi kích thước CT theo quy tắc đo. `soi_da_ra=0`.
- Kết cục phụ: số ngày từ lúc bắt đầu dùng thuốc đến ngày CT xác nhận. Không lấy ngày báo.

## 5. Thống kê

- Sỏi đã ra: số lượng và tỷ lệ.
- Sỏi chưa ra: thay đổi đoạn gần–đoạn xa và thay đổi đường kính lớn nhất.
- Biến định lượng: trung bình và độ lệch chuẩn, hoặc trung vị nếu biểu đồ lệch hoặc hai đỉnh.

## 6. Không đưa vào dictionary

Bên sỏi, số viên sỏi, ứ nước thận, điểm đau / IPSS, HU, biến cố ngoài tiêu chuẩn loại, mất theo dõi, khoa tuyển, tên thuốc giảm đau, nhãn tamsulosin tại Việt Nam, siêu âm xác nhận sỏi ra.
