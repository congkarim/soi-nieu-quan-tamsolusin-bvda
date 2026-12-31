# Quy định trình bày (checklist hình thức)

Nguồn sự thật trong repo luận văn (không bịa thêm yêu cầu):

1. File PDF quy định gốc trong `templates/` (ví dụ `Quy-dinh-LV-BSNT.pdf`).
2. Tóm tắt đã trích có kiểm chứng: `docs/requirements/tom-tat-quy-dinh-lv-bsnt.md`.
3. ADR mẫu trình bày / pipeline (ADR-003 lịch sử BSNT; **ADR-032** mặc định đề tài cơ sở).

Khi áp dụng đề tài khác: thay các đường dẫn bằng kết quả Bước 0 — dò pipeline.

## Thứ tự mặc định (đề tài cơ sở — ADR-032)

1. Bìa  
2. Danh mục chữ viết tắt  
3. Mục lục (Đặt vấn đề → Khuyến nghị; có TLTK + Phụ lục)  
4. Danh mục bảng / hình / biểu đồ (nếu có)  
5. Đặt vấn đề — **bắt đầu số trang Ả Rập**  
6. Chương 1–4  
7. Kết luận → Khuyến nghị (hai heading riêng)  
8. Tài liệu tham khảo  
9. Phụ lục  

**Không ghép:** phụ bìa, lời cảm ơn, lời cam đoan.

## Tham chiếu lịch sử BSNT / thạc sĩ (ADR-003)

PDF BSNT còn liệt kê phụ bìa, lời cảm ơn, lời cam đoan. Template này **không** dùng các phần đó làm mặc định (ADR-032). Chỉ khôi phục khi đơn vị / ADR mới yêu cầu rõ.

## Hình thức soạn thảo (điểm chốt thường gặp)

| Hạng mục | Giá trị tham chiếu BSNT |
| --- | --- |
| Khổ | A4 (210 × 297 mm) |
| Font | Times New Roman, Unicode |
| Cỡ chữ thân | 13 hoặc 14 |
| Giãn dòng | 1,5 |
| Lề trên / dưới / trái / phải | 3,5 / 3,0 / 3,5 / 2,0 cm |
| Số trang | Override đề tài: góc dưới phải; Ả Rập từ Đặt vấn đề |
| Tên bảng | Phía trên bảng |
| Tên hình / sơ đồ | Phía dưới hình |
| TLTK | Trước phụ lục; theo thứ tự trích dẫn |

## Ghi chú thích ứng đề tài cơ sở

- Không phụ bìa, không lời cảm ơn, không lời cam đoan.
- Thay tên cơ quan theo ADR dự án.
- Không ghi người hướng dẫn nếu ADR quy định không có.
- Logo: chỉ dùng file đã có trong `templates/branding/`.

Mọi điểm lệch so với quy định đã chốt phải **sửa theo quy định** và báo lại trong báo cáo task (không im lặng giữ lệch).
