# Bối cảnh dự án

## Tên dự án

TODO: Cần người dùng cung cấp — tên đề tài / tên thư mục repository.

## Mục đích

Quản lý toàn bộ quá trình xây dựng công trình nghiên cứu / luận văn theo AI Project OS **v2.0.0** (phase A–F), từ ý tưởng đến xuất DOCX/PDF sẵn sàng in.

## Vấn đề cần giải quyết

Thiếu khung làm việc có kiểm soát để agent và người dùng theo dõi bối cảnh, roadmap, task, khóa dữ liệu và nguồn nội dung nghiên cứu mà không bịa số liệu, không lẫn dữ liệu nhạy cảm vào Git, không đoán phase đang thao tác.

## Người sử dụng

- Nghiên cứu viên / học viên thực hiện đề tài.
- Coding agent (Cursor/Codex).
- Người hướng dẫn: `TODO: Cần người dùng cung cấp` nếu có.

## Phạm vi

- Workflow nghiên cứu theo phase A–F + task AI Project OS.
- Một nguồn nội dung: Markdown + BibTeX + script phân tích Python + results bundle.
- Pipeline xuất bản: Markdown → Pandoc → DOCX; PDF qua LibreOffice khi cần.
- Profile SIM / REAL (alias PRE_DATA / FINAL_REAL_DATA).

## Ngoài phạm vi

- Tự tạo số liệu / tài liệu tham khảo / kết luận giả.
- Tư vấn điều trị thay người có thẩm quyền.
- Tự nộp công trình hộ người dùng.

## Nguyên tắc thiết kế

- AI Project OS + `.ai/state.yaml` là nguồn quy ước / trạng thái máy đọc.
- Không bịa nội dung nghiên cứu; đánh dấu phần chưa biết.
- Dữ liệu gốc bất biến; không commit định danh.
- Chỉ làm đúng task / phase đã xác nhận (ADR-031).

## Công nghệ hoặc định dạng sử dụng

- AI Project OS `v2.0.0`.
- Phân tích: Python (ADR-007); không dùng SPSS mặc định.
- Pipeline: ADR-006 / ADR-009 / ADR-010 / ADR-028–030.
- Mẫu hình thức mặc định kèm template: BSNT (`templates/Quy-dinh-LV-BSNT.pdf`) — xác nhận lại nếu đơn vị khác.

## Thông tin nghiên cứu hiện có

Xem `docs/requirements/thong-tin-can-cung-cap.md`. Mọi ô bắt buộc còn `TODO` cho đến khi người dùng cung cấp.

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
