# Bối cảnh dự án

## Tên dự án

Đánh giá hiệu quả đào thải sỏi niệu quản khi sử dụng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.

Thư mục repository: `soi-nieu-quan-tamsolusin-bvda` (tên thư mục giữ như người dùng đặt; chính tả hoạt chất trên hồ sơ đề tài là **tamsulosin**).

## Mục đích

Quản lý toàn bộ quá trình xây dựng đề tài cơ sở theo AI Project OS **v2.0.0** (phase A–F), từ ý tưởng đến xuất DOCX/PDF sẵn sàng in.

## Vấn đề cần giải quyết

Đánh giá hiệu quả đào thải sỏi niệu quản khi dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh. Vấn đề, PICO và mục tiêu chung ghi tại `docs/protocol/p1-van-de-pico-muc-tieu.md`. Mục tiêu cụ thể, nhóm so sánh, vị trí/kích thước sỏi, tiêu chuẩn chọn, định nghĩa vận hành đào thải, thiết kế chi tiết và chọn mẫu chưa chốt — không suy diễn.

## Người sử dụng

- Nghiên cứu viên / học viên thực hiện đề tài.
- Coding agent (Cursor/Codex).
- Chủ nhiệm đề tài: BS CKI Nguyễn Chúc Công.
- Thành viên nhóm khác: `TODO: Cần người dùng cung cấp`.

## Phạm vi

- Workflow nghiên cứu theo phase A–F + task AI Project OS.
- Một nguồn nội dung: Markdown + BibTeX + script phân tích Python + results bundle.
- Pipeline xuất bản: Markdown → Pandoc → DOCX; PDF qua LibreOffice khi cần.
- Profile SIM / REAL (alias PRE_DATA / FINAL_REAL_DATA).
- Bootstrap A-T1: điền thông tin đã xác nhận; ô chưa biết giữ TODO.
- A-T2: điền các ô người dùng đã xác nhận; ô chưa trả lời giữ TODO. Tên đề tài chính thức đã chốt, trùng tên tạm.
- A-T3: soạn vấn đề nghiên cứu và PICO từ thông tin đã xác nhận; ô PICO chưa chốt giữ TODO. Chưa sang Phase B/C.

## Ngoài phạm vi

- Tự tạo số liệu / tài liệu tham khảo / kết luận giả.
- Tư vấn điều trị thay người có thẩm quyền.
- Tự nộp công trình hộ người dùng.
- Viết chương, tìm tài liệu, bịa cỡ mẫu / tỷ lệ / p-value / citation / thành viên nhóm chưa được nêu tên.

## Nguyên tắc thiết kế

- AI Project OS + `.ai/state.yaml` là nguồn quy ước / trạng thái máy đọc.
- Không bịa nội dung nghiên cứu; đánh dấu phần chưa biết.
- Dữ liệu gốc bất biến; không commit định danh.
- Chỉ làm đúng task / phase đã xác nhận (ADR-031).

## Công nghệ hoặc định dạng sử dụng

- AI Project OS `v2.0.0`.
- Phân tích: Python (ADR-007); không dùng SPSS mặc định (R11).
- Pipeline: ADR-006 / ADR-009 / ADR-010 / ADR-028–030.
- Mẫu hình thức (R6): của Bệnh viện Đa khoa Đông Anh. File/path: `TODO: Cần người dùng cung cấp` (chưa có file mẫu trong repo).
- Template vẫn kèm mẫu BSNT (`templates/Quy-dinh-LV-BSNT.pdf`); R15 font/lề/cấu trúc chưa xác nhận.

## Thông tin nghiên cứu hiện có

- Loại công trình: đề tài cơ sở.
- Chuyên ngành (R3): Thận Tiết niệu.
- Chủ nhiệm: BS CKI Nguyễn Chúc Công. Thành viên khác (R4b): `TODO: Cần người dùng cung cấp`.
- Cơ quan cấp trên trên bìa: Sở Y tế Hà Nội. Đơn vị: Bệnh viện Đa khoa Đông Anh.
- Năm trên bìa: 2027. Địa danh trên bìa: `TODO: Cần người dùng cung cấp`.
- Địa điểm: Bệnh viện Đa khoa Đông Anh.
- Thời gian nghiên cứu: 01/2026 đến 08/2027.
- Nguồn dữ liệu (R8): tiến cứu.
- Đạo đức (R9): chờ phê duyệt nghiên cứu; đang giai đoạn xét đề cương nghiên cứu. Số phê duyệt: chưa có.
- Tên đề tài chính thức: Đánh giá hiệu quả đào thải sỏi niệu quản khi sử dụng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.
- Mục tiêu chung: trùng tên đề tài chính thức. Mục tiêu cụ thể: `TODO: Cần người dùng cung cấp`.
- PICO đã xác nhận: P người bệnh sỏi niệu quản tại BV Đa khoa Đông Anh; I tamsulosin 0,4 mg mỗi ngày trong 1 tháng; O hiệu quả đào thải sỏi niệu quản. C (nhóm so sánh) và các chi tiết P/I/O chưa xác nhận: `TODO: Cần người dùng cung cấp`. Xem `docs/protocol/p1-van-de-pico-muc-tieu.md`.
- R10 dữ liệu hiện có: dùng dữ liệu mô phỏng để hiểu cách trình bày kết quả nghiên cứu; dữ liệu thật sẽ báo sau. Profile xuất bản giữ SIM. Không mở Phase F.
- R12 kế hoạch thống kê / biến số: chưa biết. `TODO: Cần người dùng cung cấp`. Không bịa kiểm định hay cỡ mẫu.
- R13–R17, cỡ mẫu: `TODO: Cần người dùng cung cấp`.
- Xem `docs/requirements/thong-tin-can-cung-cap.md`. Ô chưa được người dùng cung cấp giữ `TODO`.

## Các lệnh thường dùng

```sh
git status --short
python3 scripts/check_state.py
python3 scripts/stamp_provenance.py --check
./scripts/render-luan-van.sh --sim --pdf
```

## Ràng buộc

- Không commit secret, raw có định danh, `.env`.
- Không bịa metadata khoa học.
- Chi tiết: `docs/quality/quy-tac-an-toan-nghien-cuu.md`.
- Bản đồ phase: `docs/requirements/ban-do-phase-a-f.md`.
