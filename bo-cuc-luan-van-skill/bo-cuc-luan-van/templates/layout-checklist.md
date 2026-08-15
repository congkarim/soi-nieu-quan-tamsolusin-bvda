# Checklist bố cục luận văn (bản in)

## Front matter

- [ ] Bìa: 1 trang; khung (nếu yêu cầu); logo căn giữa (không firstLine); tiêu đề/metadata đúng mẫu
- [ ] Phụ bìa có trong bản in, khớp bìa, không người hướng dẫn nếu ADR quy định
- [ ] Thứ tự: Cảm ơn → Cam đoan (theo quy định)
- [ ] Chữ ký cảm ơn/cam đoan: khối phải ~1/3, chữ giữa; dòng ngày đủ chỗ trống
- [ ] Mục lục: chỉ Đặt vấn đề → Kết luận/kiến nghị; mỗi dòng có số trang; **không bullet** (•/o/); thụt lề theo cấp
- [ ] Danh mục viết tắt: cột VT hẹp, EN/VI rộng hơn; tiêu đề căn giữa
- [ ] Danh mục bảng/hình: 2 cột không viền; col1 căn đều; số trang đúng; không trang biểu đồ trống nếu không có mục

## Thân

- [ ] Số trang: góc dưới phải (hoặc đúng `page_number.position` đã chốt); Ả Rập từ Đặt vấn đề = 1
- [ ] Front matter / mục lục / danh mục không số in
- [ ] Mỗi chương bắt đầu trang mới
- [ ] Hình: chú thích dưới; không tách mồ côi
- [ ] Bảng: tên trên (căn giữa) dính bảng; header lặp; không cắt hàng; cột 1 gộp ô trùng; cột số hẹp cố định căn giữa; cột chữ giãn; full khung chữ; khoảng cách sau bảng
- [ ] Kết luận / kiến nghị: **CHƯƠNG 5** (+ 5.1 / 5.2); đúng vị trí và ngắt trang

## Back matter

- [ ] TLTK trước phụ lục (nếu quy định yêu cầu); **không** số trang
- [ ] Style tham khảo treo dòng / font đúng
- [ ] Phụ lục: tiêu đề thống nhất, thứ tự I→V (hoặc theo repo); **không** số trang
- [ ] Tóm tắt VI/EN: có/không trong đóng quyển đã chốt

## Gate

- [ ] Rebuild DOCX + PDF thành công (kể cả fill số trang + PDF lần 2 nếu có)
- [ ] Combined/PDF **không** chứa chuỗi log `Skip (` / path `danh-muc-…md`
- [ ] `inspect_pdf_layout.py` bản đồ trang hợp lý
- [ ] `check_layout_only.py` PASS hoặc giải thích di chuyển khối cố ý
- [ ] Không đụng data/analysis/bib ngoài phạm vi
