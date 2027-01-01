<!-- provenance: phase=A profile=SIM data_version=sim-v1.6 locked=true synced=2027-01-01 -->
# Thông tin cần người dùng cung cấp

Tài liệu bootstrap Phase A (AI Project OS v2). Không tự điền thay người dùng.

Cập nhật lần cuối: `2027-01-01`

Phase A đã được chủ nhiệm đồng ý mở lại. Chủ nhiệm đã chọn chủ đề: sỏi niệu quản và điều trị nội khoa hỗ trợ đào thải. Đã chốt một phần: thiết kế tiến cứu kết hợp hồi cứu; kết cục chính KC-1. Ô R4 bên dưới là tên cũ, chưa chốt lại. Còn mở: loại phim phần tiến cứu, mẫu số, kết cục phụ. Không dùng kết cục cũ làm mặc định.

## Bắt buộc trước khi đi sâu Phase A

| ID | Thông tin | Trạng thái hiện tại | Ghi chú |
| --- | --- | --- | --- |
| R1 | Ý tưởng nghiên cứu ban đầu | Đánh giá hiệu quả đào thải sỏi niệu quản đoạn xa khi dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng | Chính tả hoạt chất trên hồ sơ: tamsulosin |
| R2 | Loại công trình | Đề tài cơ sở | |
| R3 | Lĩnh vực / chuyên ngành | Thận Tiết niệu | |
| R4 | Tên dự án chính thức | Đánh giá hiệu quả đào thải sỏi niệu quản đoạn xa sử dụng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh | Tên chính thức đã đổi; chính tả hoạt chất: tamsulosin |
| R4b | Thành viên nhóm nghiên cứu | Chủ nhiệm: BS CKI Nguyễn Chúc Công. Thành viên khác: TODO: Cần người dùng cung cấp | Chỉ chủ nhiệm đã được xác nhận |

## Bắt buộc trước thiết kế trong Phase A

| ID | Thông tin | Trạng thái hiện tại | Ghi chú |
| --- | --- | --- | --- |
| R5 | Đơn vị đào tạo / cơ quan | Bệnh viện Đa khoa Đông Anh | |
| R6 | Mẫu trình bày luận văn | Bệnh viện Đa khoa Đông Anh không có file mẫu trình bày. Dùng dàn ý đã chốt tại `docs/protocol/de-cuong-chi-tiet.md` làm khung | Không có file mẫu; không tạo file mẫu. Xác nhận người dùng |
| R7 | Địa điểm–thời gian dự kiến | Địa điểm: Bệnh viện Đa khoa Đông Anh. Thời gian: 01/2026 đến 08/2027. Nơi tuyển: người bệnh đến khám, chữa bệnh tại Bệnh viện Đa khoa Đông Anh | |
| R8 | Nguồn đối tượng / dữ liệu | Tiến cứu | |
| R9 | Trạng thái đạo đức nghiên cứu | Chờ phê duyệt nghiên cứu; đang giai đoạn xét đề cương nghiên cứu | Số quyết định phê duyệt để trống có chủ đích; bản in để trống để điền tay sau. Không bịa số |

## Bắt buộc trước Phase C (biến số & dữ liệu)

| ID | Thông tin | Trạng thái hiện tại | Ghi chú |
| --- | --- | --- | --- |
| R10 | Dữ liệu hiện có | Dùng dữ liệu mô phỏng để hiểu cách trình bày kết quả nghiên cứu; dữ liệu thật sẽ báo sau | Profile SIM; `LOCK-SIM` `sim-v1.3`; chưa có dữ liệu thật; không mở Phase F |
| R11 | Công cụ thống kê | Python (mặc định ADR-007) | Xác nhận lại nếu khác |
| R12 | Kế hoạch thống kê / biến số | Kế hoạch thống kê mô tả đã đồng ý: số lượng và tỷ lệ sỏi đã ra khi CT xác nhận; với sỏi chưa ra, mô tả thay đổi đoạn gần–đoạn xa và thay đổi đường kính lớn nhất trên CT không cản quang; biến định lượng dùng trung bình và độ lệch chuẩn, hoặc trung vị nếu phân bố lệch; không kiểm định so sánh vì một nhóm. Phân bố lệch: dùng trung vị khi biểu đồ cho thấy lệch; nếu không thì dùng trung bình và độ lệch chuẩn. Dictionary C-T12 tại `data/dictionaries/bien-so-tamsulosin.yaml`; chủ nhiệm xác nhận quy tắc đo sỏi, đường kính lớn nhất là biến phân tích chính; sỏi đã ra chỉ khi CT xác nhận | LOCK-VAR `var-v1.2`; LOCK-SIM `sim-v1.3` |

## Bắt buộc trước Phase E (đóng gói bản SIM)

| ID | Thông tin | Trạng thái hiện tại | Ghi chú |
| --- | --- | --- | --- |
| R13 | Quy tắc trích dẫn | TODO: Cần người dùng cung cấp | |
| R14 | Thành phần nộp | TODO: Cần người dùng cung cấp | |
| R15 | Font, lề, cấu trúc | TODO: Cần người dùng cung cấp | Template kèm mẫu BSNT; chưa xác nhận dùng mẫu này |
| R16 | Tạp chí / thể lệ bài báo | TODO: Cần người dùng cung cấp | |
| R17 | Logo cơ quan | TODO: Cần người dùng cung cấp | |
