# Codebook biến số — C-T2

Trạng thái: `CONFIRMED`. Người dùng đã xác nhận các quy tắc mã hóa ngày `2026-12-31`. Không thêm biến ngoài protocol.

Nguồn: `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/p1-van-de-pico-muc-tieu.md`, `docs/protocol/p2-thiet-ke-chon-mau.md`, và xác nhận người dùng tại C-T2. File máy đọc: `data/dictionaries/bien-so-tamsulosin.yaml`.

Không dùng codebook này làm số liệu nghiên cứu. Không có dòng người bệnh trong file này.

## 1. Phạm vi

Bộ biến phục vụ mô tả trên một nhóm người bệnh sỏi niệu quản đoạn xa dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.

Không có nhóm so sánh. Không kiểm định so sánh. Không ghi mức ý nghĩa hay p-value.

Đề cương không tính cỡ mẫu. Codebook không ghi số cỡ mẫu nghiên cứu.

## 2. Xác nhận C-T2

- Giới mã hóa `nam` / `nu`.
- Tuổi tính theo năm tròn đã hoàn thành; không thu thập ngày sinh đầy đủ.
- Cỡ sỏi tính bằng mm trên CT tiết niệu không cản quang.
- Không bắt buộc CT sau 1 tháng nếu sỏi đã ra.
- CT đánh giá kết cục là CT tiết niệu không cản quang.
- Thời điểm sỏi ra ghi theo ngày người bệnh báo hoặc ngày khám.
- Không thêm biến ngoài protocol.

## 3. Biến

| Tên biến | Nhãn | Kiểu | Quy tắc đã xác nhận |
| --- | --- | --- | --- |
| `ma_nc` | Mã nghiên cứu ẩn danh | chuỗi | Không dùng số hồ sơ gốc |
| `nhan_du_lieu` | `SIM` hoặc `THAT` | phân loại | R10: hiện dùng dữ liệu mô phỏng |
| `tuoi_nam` | Tuổi theo năm tròn | số nguyên | Trên 18; năm tròn |
| `gioi` | Giới | `nam` / `nu` | Mã đã xác nhận |
| `soi_nq_doan_xa` | Sỏi niệu quản đoạn xa lúc chọn | 0/1 | Đối tượng đã xác nhận |
| `co_soi_luc_chon_mm` | Cỡ sỏi lúc chọn, mm | số | Dưới 10 mm trên CT không cản quang |
| `ct_khong_can_quang_luc_chon` | CT không cản quang lúc chọn | 0/1 | Cách lấy cỡ sỏi |
| `tc_chon_*` | Năm tiêu chuẩn chọn | 0/1 | PICO mục 4 |
| `tc_loai_*` | Bốn nhóm tiêu chuẩn loại | 0/1 | PICO mục 4 |
| `dung_tamsulosin_0_4mg` | Tamsulosin 0,4 mg mỗi ngày | 0/1 | Can thiệp đã xác nhận |
| `harnal_ocas_sang_truoc_an` | Harnal Ocas, một viên mỗi sáng trước ăn | 0/1 | Cách dùng đã xác nhận |
| `dung_giam_dau_khi_dau` | Giảm đau khi đau | 0/1 | Không thêm tên thuốc |
| `dung_thuoc_ho_tro_tong_soi_khac` | Thuốc hỗ trợ tống sỏi khác | 0/1 | Protocol: không dùng |
| `ngay_bat_dau_tamsulosin` | Ngày bắt đầu thuốc | ngày | Mốc cho kết cục phụ |
| `soi_ra_truoc_het_1_thang` | Sỏi ra trước hết 1 tháng | 0/1 | Xử trí đã xác nhận |
| `ngay_soi_ra` | Ngày sỏi ra | ngày | Ngày người bệnh báo hoặc ngày khám |
| `da_dung_tamsulosin_khi_soi_ra` | Dừng tamsulosin khi sỏi ra sớm | 0/1 | Xử trí đã xác nhận |
| `ngay_ct_sau_1_thang` | Ngày CT không cản quang sau 1 tháng | ngày | Không bắt buộc nếu sỏi đã ra |
| `ct_sau_1_thang_khong_con_soi_nq` | CT không cản quang không còn sỏi niệu quản | 0/1 | Để trống nếu sỏi đã ra và không chụp |
| `soi_da_ra` | Sỏi đã ra | 0/1 | Kết cục chính; số lượng và tỷ lệ |
| `vi_tri_soi_con_lai` | Đoạn gần / đoạn xa nếu chưa ra | phân loại | CT không cản quang |
| `co_soi_sau_theo_doi_mm` | Cỡ sỏi nếu chưa ra, mm | số | CT không cản quang |
| `thay_doi_doan` | Đổi đoạn nếu chưa ra | phân loại | Dẫn xuất |
| `thay_doi_co_mm` | Đổi cỡ nếu chưa ra, mm | số | Dẫn xuất |
| `so_ngay_den_khi_soi_ra` | Số ngày đến khi sỏi ra | số nguyên | Kết cục phụ |

## 4. Kết cục

- Nếu sỏi đã ra theo ngày người bệnh báo hoặc ngày khám: `soi_da_ra=1`; không bắt buộc CT sau 1 tháng.
- Nếu sỏi chưa ra: chụp CT tiết niệu không cản quang sau 1 tháng; không còn sỏi niệu quản thì `soi_da_ra=1`; nếu còn thì phân loại đoạn gần / đoạn xa và ghi cỡ bằng mm.

## 5. Thống kê sẽ dùng sau khi khóa SIM

- Sỏi đã ra: số lượng và tỷ lệ.
- Sỏi chưa ra: thay đổi đoạn gần–đoạn xa và thay đổi cỡ.
- Biến định lượng: trung bình và độ lệch chuẩn, hoặc trung vị nếu biểu đồ lệch.

C-T2 chưa chạy phân tích và chưa tạo `results.json`. `LOCK-SIM` chưa chạy.

## 6. Không đưa vào dictionary

Người dùng xác nhận không thêm biến ngoài protocol: bên sỏi, số viên sỏi, ứ nước thận, điểm đau / IPSS, HU, biến cố ngoài tiêu chuẩn loại, mất theo dõi, khoa tuyển, tên thuốc giảm đau, nhãn tamsulosin tại Việt Nam.
