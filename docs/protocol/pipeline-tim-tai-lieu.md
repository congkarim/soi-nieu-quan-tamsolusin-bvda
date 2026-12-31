<!-- provenance: phase=C profile=SIM data_version=sim-v1.3 locked=true synced=2026-12-31 -->
# Pipeline tìm tài liệu (khung tái dùng)

Ngày tạo khung: `2026-08-26`.  
Nguồn phương pháp: thích ứng từ tutorial Hypergraph / Hermes (PDF hướng dẫn đặt vào `references/inbox/` khi đề tài mới cần).  
**Đây là stub topic-agnostic.** Điền PICO / query / corpus theo đề tài mới — không mang corpus đề tài cũ.

## 1. Nguyên tắc

1. **Đóng băng protocol trước khi tìm** (freeze protocol before search).
2. Agent chỉ hỗ trợ lặp lại: mở rộng query, ứng viên, đọc đúng phần chỉ định, ghi ma trận — **người nghiên cứu** quyết định phạm vi, chọn/loại và diễn giải khoảng trống.
3. Không viết tổng quan hoàn chỉnh trước khi có evidence matrix đã kiểm tra nguồn.
4. Không bịa metadata, DOI, venue, kết quả hay vị trí trích dẫn. Snippet tìm kiếm **không** đủ làm bằng chứng.
5. Hai lớp kiểm tra: (a) schema/validator nội bộ nếu có; (b) mở URL/PDF chính thức để xác minh thủ công.

## 2. Map sản phẩm → cấu trúc repo

| Deliverable | File / thư mục |
| --- | --- |
| Protocol tìm kiếm | `references/chien-luoc-tim-kiem.md` (+ file này) |
| Search log | `references/source-log.md` |
| Evidence matrix | `references/evidence-matrix.md` |
| Gap analysis | `references/khoang-trong-nghien-cuu.md` |
| PDF / fulltext | `references/library/` + đăng ký `library.bib` khi đã xác minh |
| Ghi chú đọc | `references/notes/` |

## 3. Sáu bước vận hành

| Bước | Việc | Đầu ra |
| --- | --- | --- |
| 1 | Duyệt / đóng băng protocol | `chien-luoc-tim-kiem.md` |
| 2 | Chạy query grid + ghi search log | `source-log.md` |
| 3 | Sàng lọc nguồn | cập nhật status trong source-log / matrix |
| 4 | Trích xuất evidence matrix | `evidence-matrix.md` |
| 5 | Kiểm tra nguồn chính thức | checklist + `[CẦN XÁC MINH]` nếu thiếu full text |
| 6 | Gap có điều kiện | `khoang-trong-nghien-cuu.md` |

Chính sách năm / tỷ lệ tài liệu tiếng Việt: ADR-008 (đề tài mới được phép viết lại).

## 4. Cổng dừng (gates)

- **Gate 1 — Protocol:** có phạm vi, chọn/loại, query grid; **dừng xin duyệt** — chưa search.
- **Gate 2 — Discovery:** search + log; dừng sau sàng ứng viên.
- **Gate 3 — Verification:** mở trang/PDF chính thức; mọi claim có page/section/table/figure.
- **Gate 4 — Audit:** kiểm tra nhất quán; duyệt người.
- **Gate 5 — Synthesis:** gap + hướng; gắn nhãn bằng chứng.

## 5. Những gì không làm

- Copy corpus / gap từ đề tài khác vào tổng quan luận văn mới.
- Thêm DOI/PMID chưa mở và xác minh.
- Đánh Phase B `DONE` khi mới chỉ có protocol.

## 6. Agent phụ trách

Xem `.ai/agents/B1-tim-tai-lieu.md`, `B2-sang-loc-trich-xuat.md`, `B3-quan-tri-trich-dan.md`.
