# Phân tích mẫu đề cương TVB-01 (tham chiếu cấu trúc)

Ngày đo: `2026-08-05`.  
Nguồn (ngoài Git): `/home/congnc/Documents/NCKH 2026/1. Thoát vị bẹn 1 lỗ/de_cuong_TVB-01-trocart-v01.docx`  
Đã render: PDF A4 18 trang + ảnh trang (`pdftoppm`) để quan sát bố cục — không chỉ trích text.

## Vai trò trong dự án

Mẫu này là **tham chiếu cấu trúc đề cương** (thứ tự chương–mục, bảng kết quả dự kiến, phụ lục CRF/dictionary).  
**Không** phải nguồn sự thật về lề, font theme, số trang hay bìa luận văn nộp.

Hình thức luận văn nộp: quy định BSNT thích ứng (ADR-003) + thông số đã chốt trong `templates/format-luan-van.yaml` (ADR-010) — **bộ lề B**.

## Thông số kỹ thuật đã đo trên DOCX

| Hạng mục | Giá trị mẫu |
| --- | --- |
| Khổ | A4 (21,0 × 29,7 cm), dọc |
| Số section | 1 |
| Lề T/B/L/R | 2,54 / 2,54 / 2,54 / 2,54 cm |
| Gutter | 0 |
| `w:pgBorders` | Không |
| Header / footer / số trang | Không (trống, không field) |
| Số bảng | 19 (kết quả dự kiến + codebook) |
| Border bảng | Lưới `single`, `sz=4`, `color=auto` |
| Page break tường minh | Gần như không; chảy liên tục |

## Styles mẫu (hạn chế)

- Dùng: `Title`, `Heading 1–3`, `List Paragraph`; phần lớn đoạn body **không** gắn style có tên (python-docx báo `None` / Normal theme).
- Heading theme Word: màu xanh (`#2E74B5` / `#1F4D78`) — **không** dùng cho luận văn.
- Không có hệ `LV_*`.
- `docDefaults` spacing: before 144 twips, after 72 twips; font chạy theo theme (không Times tường minh trên run).

## Cấu trúc nội dung mẫu (tóm tắt)

1. Title (tên đề tài) — **không** trang bìa chuẩn / không khung.
2. Đặt vấn đề (+ mục tiêu dạng danh sách).
3. Chương 1. Tổng quan tài liệu (1.1–1.4…).
4. Chương 2. Đối tượng và phương pháp (2.1–2.5…); hierarchy đôi khi lệch (một số mục gắn H1).
5. Chương 3. Kết quả nghiên cứu — bảng 3.1–3.14 với ô `_____`.
6. Phụ lục I — phiếu thu thập (CRF).
7. Phụ lục 2 — codebook gắn nhãn SPSS 25.

Không có: phụ bìa, cam đoan, cảm ơn, mục lục Word, danh mục bảng/hình, Chương 4, kết luận, TLTK Vancouver số.

## Áp dụng / không áp dụng

| Lấy từ mẫu | Không lấy từ mẫu |
| --- | --- |
| Thứ tự Đặt vấn đề → TQ → PP → KQ → phụ lục công cụ/dictionary | Lề 2,54 cm |
| Cách đặt caption bảng phía trên + bảng lưới | Heading màu xanh |
| Ô trống kết quả dự kiến (tương đương PRE_DATA) | Codebook gắn SPSS (dự án dùng Python, ADR-007) |
| Gợi ý mục tiểu mục kỹ thuật PEC | Bỏ qua bìa khung / số trang |

## Cấu hình dự án đã chốt (đối chiếu)

Xem `templates/format-luan-van.yaml`:

- Lề BSNT: trên 3,5 / dưới 3,0 / trái 3,5 / phải 2,0 cm.
- Times New Roman 13 pt, giãn dòng 1,5.
- Số trang đầu trang giữa; La Mã front matter; Ả Rập từ Đặt vấn đề.
- Bìa có `pgBorders` trên section riêng.
