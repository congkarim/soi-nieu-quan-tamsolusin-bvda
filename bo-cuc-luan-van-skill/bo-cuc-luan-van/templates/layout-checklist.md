# Checklist bố cục luận văn (bản in)

## Front matter

- [ ] Bìa: 1 trang; khung (nếu yêu cầu); logo căn giữa (không firstLine); tiêu đề/metadata đúng mẫu
- [ ] **Không** phụ bìa / lời cảm ơn / lời cam đoan trong bản mặc định đề tài cơ sở (ADR-032)
- [ ] Thứ tự: Bìa → Danh mục chữ viết tắt → Mục lục → Danh mục bảng/hình/biểu đồ
- [ ] Mục lục: Đặt vấn đề → Khuyến nghị; có dòng TLTK + Phụ lục; thân có số trang; TLTK/Phụ lục không số; **không bullet**; thụt lề theo cấp
- [ ] Danh mục viết tắt: cột VT hẹp, EN/VI rộng hơn; tiêu đề căn giữa
- [ ] Danh mục bảng/hình: 2 cột không viền; col1 căn đều; số trang đúng; không trang biểu đồ trống nếu không có mục

## Thân

- [ ] Số trang: góc dưới phải (hoặc đúng `page_number.position` đã chốt); Ả Rập từ Đặt vấn đề = 1
- [ ] Front matter / mục lục / danh mục không số in
- [ ] Mỗi chương / Kết luận / Khuyến nghị bắt đầu trang mới
- [ ] Hình: chú thích dưới; không tách mồ côi
- [ ] Bảng: tên trên (căn giữa) dính bảng; header lặp; không cắt hàng; cột 1 gộp ô trùng; cột số hẹp cố định căn giữa; cột chữ giãn; full khung chữ; khoảng cách sau bảng
- [ ] Kết luận và Khuyến nghị: hai heading `# KẾT LUẬN` / `# KHUYẾN NGHỊ` (không Chương 5)

## Back matter

- [ ] TLTK trước phụ lục; **không** số trang
- [ ] Style tham khảo treo dòng / font đúng
- [ ] Phụ lục: tiêu đề thống nhất, thứ tự I→IV (hoặc theo repo); **không** số trang
- [ ] Tóm tắt VI/EN: chỉ bài báo, không trong đóng quyển mặc định

## Gate

- [ ] Rebuild DOCX + PDF thành công (kể cả fill số trang + PDF lần 2 nếu có)
- [ ] Combined/PDF **không** chứa chuỗi log `Skip (` / path `danh-muc-…md`
- [ ] Combined **không** chứa «PHỤ BÌA», «LỜI CẢM ƠN», «LỜI CAM ĐOAN»
- [ ] `inspect_pdf_layout.py` bản đồ trang hợp lý
- [ ] `check_layout_only.py` PASS hoặc giải thích di chuyển khối cố ý
- [ ] Không đụng data/analysis/bib ngoài phạm vi
