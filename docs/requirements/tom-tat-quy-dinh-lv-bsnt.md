<!-- provenance: phase=C profile=SIM data_version=sim-v1.0 locked=true synced=2026-12-31 -->
# Tóm tắt quy định trình bày (từ mẫu BSNT)

Nguồn: `templates/Quy-dinh-LV-BSNT.pdf`  
Tiêu đề trên file: “PHỤ LỤC VÀ MỘT SỐ YÊU CẦU THỰC HIỆN LUẬN VĂN BSNT”  
Trích bằng `pdftotext` ngày `2026-08-03`.  
Đây là **tóm tắt có kiểm chứng từ PDF**, không thay thế file gốc. Không suy diễn thêm yêu cầu ngoài PDF.

## Phạm vi áp dụng theo PDF

- Yêu cầu nội dung và hình thức cho **luận văn thạc sĩ / bác sĩ nội trú**.
- Mẫu bìa/phụ bìa trong phụ lục gắn với **Trường Đại học Y Hà Nội**.

## Ghi chú template (mặc định khung)

- PDF này là **mẫu hình thức mặc định** kèm template (font, lề, cấu trúc chương). Đề tài mới xác nhận lại nếu đơn vị khác (R6 / R15).
- Tên cơ quan, người hướng dẫn, và logo **không khóa** theo một bệnh viện. Điền theo đề tài mới; logo đặt tại `templates/branding/` khi người dùng cung cấp file.
- ADR-003 ghi thích ứng lịch sử của một đề tài trước; trên template hiện tại không dùng các tên cơ quan đó làm mặc định vận hành.
- Bố cục ghép mặc định đề tài cơ sở theo **ADR-032**: không phụ bìa / lời cảm ơn / lời cam đoan; danh mục viết tắt trước mục lục; Kết luận và Khuyến nghị tách heading. Thứ tự front matter trong PDF BSNT ở mục dưới chỉ là **nội dung gốc của PDF**, không phải thứ tự ghép của template.
- Gói nộp (luận văn ± bài báo) xác nhận theo R14 / R16 của từng đề tài.

## Quy mô và cấu trúc (theo PDF)

- Độ dài: khoảng **20.000–25.000 chữ** (~**60–80 trang**, không kể ảnh, tài liệu tham khảo, phụ lục).
- Cấu trúc thông thường:
  - Đặt vấn đề: 1–2 trang
  - Chương 1 Tổng quan: 15–20 trang
  - Chương 2 Đối tượng và phương pháp: 2–6 trang
  - Chương 3 Kết quả: 20–25 trang
  - Chương 4 Bàn luận: 20–25 trang
  - Kết luận: 1–2 trang
  - Kiến nghị: không bắt buộc
  - Tài liệu tham khảo; Phụ lục

## Thứ tự phần đầu (front matter) theo PDF

1. Bìa cứng (mẫu Phụ lục 1; nhận diện ĐHYHN)
2. Trang phụ bìa (Phụ lục 2)
3. Lời cảm ơn
4. Lời cam đoan
5. Mục lục (Phụ lục 3)
6. Danh mục chữ viết tắt (nếu có)
7. Danh mục bảng, biểu, sơ đồ, hình vẽ
8. Đặt vấn đề — **bắt đầu đánh số trang Ả Rập**

## Hình thức soạn thảo (theo PDF)

| Hạng mục | Quy định trong PDF |
| --- | --- |
| Font | Times New Roman, Unicode |
| Cỡ chữ | 13 hoặc 14 |
| Giãn dòng | 1,5 lines |
| Lề trên | 3,5 cm |
| Lề dưới | 3,0 cm |
| Lề trái | 3,5 cm |
| Lề phải | 2 cm |
| Số trang | Giữa, phía trên; từ Đặt vấn đề bằng Ả Rập |
| Khổ bìa (Phụ lục 1) | 210 × 297 mm |

## Bảng, hình, viết tắt, phụ lục (điểm chính)

- Không trình bày cùng một kết quả vừa bằng bảng vừa bằng đồ thị để kéo dài trang.
- Đánh số bảng/hình gắn với số chương (ví dụ Hình 3.4).
- Tên bảng phía trên; tên hình/sơ đồ/biểu đồ phía dưới.
- Hạn chế viết tắt; nếu nhiều thì có danh mục.
- Phụ lục có thể gồm mẫu biểu, số liệu minh họa; danh sách bệnh nhân theo quy định (**không ghi đầy đủ họ tên**, có mã hồ sơ, xác nhận cơ sở và người hướng dẫn).
- Phụ lục không dày hơn phần chính.

## Tài liệu tham khảo và trích dẫn (theo PDF)

- Chỉ gồm tài liệu được trích dẫn/sử dụng/đề cập trong luận văn.
- Sắp xếp theo **thứ tự xuất hiện (trích dẫn)** trong văn bản; không phân biệt ngôn ngữ.
- Trích dẫn theo **số trong ngoặc vuông**, ví dụ `[15]`; có thể kèm trang `[15, 314-315]`; nhiều nguồn: `[19], [25], [41]`.
- Không nên dùng luận văn/luận án/Website; hạn chế sách giáo khoa (theo PDF).
- Tên tài liệu nước ngoài giữ nguyên văn; không phiên âm/dịch.
- Định dạng chi tiết bài báo/sách: xem ví dụ trong PDF gốc (không sao chép lại toàn bộ tại đây để tránh lệch).

## Bảo vệ (theo PDF)

- Trình bày PowerPoint; tối đa 20 phút; sau đó trả lời hội đồng.
- Điểm công bố ngay sau bảo vệ.

## Metadata file PDF (đã đọc)

- Số trang: 9
- Producer metadata: doPDF Ver 7.3; CreationDate metadata: 2013-12-28
- Không xác minh đây có phải bản quy định mới nhất của đơn vị hay không: `CHƯA XÁC MINH`
