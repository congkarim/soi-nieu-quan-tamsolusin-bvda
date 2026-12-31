# Bối cảnh dự án

## Tên dự án

Đánh giá hiệu quả đào thải sỏi niệu quản khi sử dụng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh.

Thư mục repository: `soi-nieu-quan-tamsolusin-bvda` (tên thư mục giữ như người dùng đặt; chính tả hoạt chất trên hồ sơ đề tài là **tamsulosin**).

## Mục đích

Quản lý toàn bộ quá trình xây dựng đề tài cơ sở theo AI Project OS **v2.0.0** (phase A–F), từ ý tưởng đến xuất DOCX/PDF sẵn sàng in.

## Vấn đề cần giải quyết

Đánh giá hiệu quả đào thải sỏi niệu quản khi dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh. PICO, mục tiêu, thiết kế và chọn mẫu chưa chốt — không suy diễn.

## Người sử dụng

- Nghiên cứu viên / học viên thực hiện đề tài.
- Coding agent (Cursor/Codex).
- Người hướng dẫn / chủ nhiệm / thành viên nhóm: `TODO: Cần người dùng cung cấp`.

## Phạm vi

- Workflow nghiên cứu theo phase A–F + task AI Project OS.
- Một nguồn nội dung: Markdown + BibTeX + script phân tích Python + results bundle.
- Pipeline xuất bản: Markdown → Pandoc → DOCX; PDF qua LibreOffice khi cần.
- Profile SIM / REAL (alias PRE_DATA / FINAL_REAL_DATA).
- Bootstrap A-T1: điền thông tin đã xác nhận; ô chưa biết giữ TODO.

## Ngoài phạm vi

- Tự tạo số liệu / tài liệu tham khảo / kết luận giả.
- Tư vấn điều trị thay người có thẩm quyền.
- Tự nộp công trình hộ người dùng.
- Viết chương, tìm tài liệu, bịa cỡ mẫu / tỷ lệ / p-value / thời gian nghiên cứu / thành viên nhóm trong A-T1.

## Nguyên tắc thiết kế

- AI Project OS + `.ai/state.yaml` là nguồn quy ước / trạng thái máy đọc.
- Không bịa nội dung nghiên cứu; đánh dấu phần chưa biết.
- Dữ liệu gốc bất biến; không commit định danh.
- Chỉ làm đúng task / phase đã xác nhận (ADR-031).

## Công nghệ hoặc định dạng sử dụng

- AI Project OS `v2.0.0`.
- Phân tích: Python (ADR-007); không dùng SPSS mặc định (R11).
- Pipeline: ADR-006 / ADR-009 / ADR-010 / ADR-028–030.
- Mẫu hình thức: `TODO: Cần người dùng cung cấp` (R6). Template kèm mẫu BSNT (`templates/Quy-dinh-LV-BSNT.pdf`) — xác nhận lại nếu đơn vị dùng mẫu khác.

## Thông tin nghiên cứu hiện có

- Loại công trình: đề tài cơ sở.
- Địa điểm: Bệnh viện Đa khoa Đông Anh.
- Thời gian nghiên cứu: `TODO: Cần người dùng cung cấp`.
- Chuyên ngành (R3), thành viên (R4b), nguồn dữ liệu, đạo đức, cỡ mẫu: `TODO: Cần người dùng cung cấp`.
- Xem `docs/requirements/thong-tin-can-cung-cap.md`. Mọi ô bắt buộc còn `TODO` cho đến khi người dùng cung cấp.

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
