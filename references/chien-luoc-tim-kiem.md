# Chiến lược tìm kiếm — B-T1

Trạng thái: protocol tìm kiếm khởi động Phase B, ngày `2026-12-31`.  
Nguồn khóa: `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/p1-van-de-pico-muc-tieu.md`.  
Chính sách năm / tỷ lệ tiếng Việt: ADR-008.

Người dùng đã xác nhận mở Phase B sau khi cổng Phase A đủ. File này đóng băng phạm vi trước khi ghi nhận kết quả tìm.

## 1. Câu hỏi tìm

Bằng chứng nào đã được công bố về điều trị tống sỏi bằng thuốc, gồm tamsulosin, cho sỏi niệu quản đoạn xa / 1/3 dưới, ở người lớn, và hướng dẫn nào nêu chỉ định medical expulsive therapy?

PICO đối chiếu:

- P: người lớn, sỏi niệu quản đoạn xa, cỡ dưới 10 mm.
- I: tamsulosin; đề tài dùng 0,4 mg mỗi ngày trong 1 tháng.
- C: đề tài không có nhóm so sánh; y văn đối chiếu thường có giả dược hoặc chăm sóc chuẩn.
- O: sỏi đã ra; thời gian đến khi sỏi ra.

## 2. Phạm vi

Đưa vào khi nguồn khớp ít nhất một ý:

- Hướng dẫn quốc tế hoặc Việt Nam về sỏi tiết niệu / medical expulsive therapy.
- Thử nghiệm, tổng quan, hoặc nghiên cứu quan sát về tamsulosin hoặc thuốc chẹn alpha cho sỏi niệu quản, ưu tiên đoạn xa.
- Nghiên cứu Việt Nam về tamsulosin và sỏi niệu quản 1/3 dưới hoặc đoạn chậu.

Loại khi:

- Trẻ em, thú y, hoặc chỉ hỗ trợ sau tán sỏi / trước nội soi, trừ khi ghi rõ là nguồn liên quan hạn chế.
- Chỉ so sánh tamsulosin với thuốc khác mà không có nhánh tamsulosin đơn thuần liên quan câu hỏi, giữ `pending` nếu chưa đọc toàn văn.
- Metadata chưa mở được trang nguồn chính thức.

## 3. Chính sách năm

- Kinh điển (`kinh_dien`): thử nghiệm then chốt và hướng dẫn nền, không hạn năm.
- Kỹ thuật (`ky_thuat`): ưu tiên từ 2020; nguồn trước 2020 vẫn giữ nếu là thử nghiệm hoặc tổng quan then chốt.
- Không hạn số lượng.

## 4. Tỷ lệ tiếng Việt

Danh mục cuối dùng/trích dẫn: tiếng Việt ≥ 20% (ADR-008). B-T6 giữ tối đa 30 nguồn đã xác minh; đếm ghi ở `source-log.md`. B-T7: người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30. Waiver ghi tại ADR-008.

## 5. Cổng tìm

| Cổng | Việc | Trạng thái B-T6 |
| --- | --- | --- |
| PubMed / NCBI E-utilities | Thử nghiệm, tổng quan quốc tế | Đã sàng đủ; B-T6 giữ RCT/tổng quan then chốt trong 30 nguồn |
| Uroweb / PDF EAU 2026 | Hướng dẫn | Giữ trong danh mục 30 |
| Tạp chí / kho Việt Nam | Bài và luận văn trong nước | Giữ 3 nguồn tiếng Việt đã xác minh; không thêm danh mục hoặc toàn văn chưa mở trang chính thức |
| Google Scholar / web | Phát hiện ứng viên | Đã dùng để tìm URL; không dùng snippet làm bằng chứng |

Query đã chạy ghi tại `source-log.md`.

## 6. Quy tắc xác minh

- Chỉ đưa vào `library.bib` khi đã mở trang nguồn và xác minh tiêu đề, tác giả, năm, và DOI/PMID/URL nếu có.
- Không bịa DOI, PMID, tác giả, số liệu.
- Mục chưa mở đủ: `CHƯA XÁC MINH`.
- Không viết chương tổng quan (Phase D).
- Không sang Phase C.
