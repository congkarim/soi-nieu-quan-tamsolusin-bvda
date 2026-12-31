# Codebook biến số — bản nháp C-T1

Trạng thái: `DRAFT`. `LOCK-VAR` vẫn `OPEN`. Chưa khóa.

Nguồn: chỉ dữ kiện đã xác nhận tại `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/p1-van-de-pico-muc-tieu.md` và `docs/protocol/p2-thiet-ke-chon-mau.md`. File máy đọc: `data/dictionaries/bien-so-tamsulosin.yaml`.

Không dùng codebook này làm số liệu nghiên cứu. Không có dòng người bệnh trong file này.

## 1. Phạm vi

Bộ biến phục vụ mô tả trên một nhóm người bệnh sỏi niệu quản đoạn xa dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.

Không có nhóm so sánh. Không kiểm định so sánh. Không ghi mức ý nghĩa hay p-value.

Đề cương không tính cỡ mẫu. Codebook không ghi số cỡ mẫu nghiên cứu.

## 2. Biến đã đưa vào bản nháp

| Tên biến | Nhãn | Kiểu | Nguồn protocol |
| --- | --- | --- | --- |
| `ma_nc` | Mã nghiên cứu ẩn danh | chuỗi | Vận hành; không dùng số hồ sơ gốc |
| `nhan_du_lieu` | `SIM` hoặc `THAT` | phân loại | R10: hiện dùng dữ liệu mô phỏng |
| `tuoi_nam` | Tuổi, năm | số nguyên | Tuổi trên 18 |
| `gioi` | Giới | `nam` / `nu` | Giới không cố định |
| `soi_nq_doan_xa` | Sỏi niệu quản đoạn xa lúc chọn | 0/1 | Đối tượng đã xác nhận |
| `co_soi_luc_chon_mm` | Cỡ sỏi lúc chọn, mm | số | Cỡ dưới 10 mm trên CT không cản quang |
| `ct_khong_can_quang_luc_chon` | CT không cản quang lúc chọn | 0/1 | Cách lấy cỡ sỏi đã xác nhận |
| `tc_chon_*` | Năm tiêu chuẩn chọn | 0/1 | PICO mục 4 |
| `tc_loai_*` | Bốn nhóm tiêu chuẩn loại | 0/1 | PICO mục 4 |
| `dung_tamsulosin_0_4mg` | Tamsulosin 0,4 mg mỗi ngày | 0/1 | Can thiệp đã xác nhận |
| `harnal_ocas_sang_truoc_an` | Harnal Ocas, một viên mỗi sáng trước ăn | 0/1 | Cách dùng đã xác nhận |
| `dung_giam_dau_khi_dau` | Giảm đau khi đau | 0/1 | Thuốc dùng kèm đã xác nhận |
| `dung_thuoc_ho_tro_tong_soi_khac` | Thuốc hỗ trợ tống sỏi khác | 0/1 | Protocol: không dùng |
| `ngay_bat_dau_tamsulosin` | Ngày bắt đầu thuốc | ngày | Mốc cho kết cục phụ |
| `soi_ra_truoc_het_1_thang` | Sỏi ra trước hết 1 tháng | 0/1 | Xử trí đã xác nhận |
| `ngay_soi_ra` | Ngày sỏi ra | ngày | Ghi thời điểm sỏi ra |
| `da_dung_tamsulosin_khi_soi_ra` | Dừng tamsulosin khi sỏi ra sớm | 0/1 | Xử trí đã xác nhận |
| `ngay_ct_sau_1_thang` | Ngày CT sau 1 tháng | ngày | Theo dõi CT đã xác nhận |
| `ct_sau_1_thang_khong_con_soi_nq` | CT sau 1 tháng không còn sỏi niệu quản | 0/1 | Định nghĩa sỏi đã ra |
| `soi_da_ra` | Sỏi đã ra | 0/1 | Kết cục chính; số lượng và tỷ lệ |
| `vi_tri_soi_con_lai` | Đoạn gần / đoạn xa nếu chưa ra | phân loại | Kết cục khi sỏi chưa ra |
| `co_soi_sau_theo_doi_mm` | Cỡ sỏi nếu chưa ra, mm | số | CT không cản quang |
| `thay_doi_doan` | Đổi đoạn nếu chưa ra | phân loại | Dẫn xuất |
| `thay_doi_co_mm` | Đổi cỡ nếu chưa ra, mm | số | Dẫn xuất |
| `so_ngay_den_khi_soi_ra` | Số ngày đến khi sỏi ra | số nguyên | Kết cục phụ |

## 3. Thống kê sẽ dùng sau khi khóa

- Sỏi đã ra: số lượng và tỷ lệ.
- Sỏi chưa ra: thay đổi đoạn gần–đoạn xa và thay đổi cỡ.
- Biến định lượng: trung bình và độ lệch chuẩn, hoặc trung vị nếu biểu đồ lệch.
- Phân bố lệch: dùng trung vị khi biểu đồ cho thấy lệch; nếu không thì dùng trung bình và độ lệch chuẩn.

C-T1 chưa chạy phân tích và chưa tạo `results.json`.

## 4. Chưa đưa vào dictionary

Các mục sau không có trong protocol đã xác nhận, nên không lập biến:

- Bên sỏi; số viên sỏi; ứ nước thận; điểm đau / IPSS; HU; biến cố ngoài tiêu chuẩn loại; mất theo dõi.
- Khoa tuyển cụ thể.
- Nhãn tamsulosin tại Việt Nam: `CHƯA XÁC MINH`.

## 5. Việc người dùng cần xác nhận trước `LOCK-VAR`

- Danh sách biến và mã `nam` / `nu`.
- Cách tính tuổi và cách đo cỡ sỏi trên CT.
- Có chụp CT sau 1 tháng khi sỏi đã ra sớm hay không.
- CT đánh giá kết cục là CT tiết niệu nói chung hay bắt buộc không cản quang.
- Cách ghi thời điểm sỏi ra.
- Có bổ sung biến nào ở mục 4 hay không.

Chưa chạy `scripts/lock_data.py variables`.
