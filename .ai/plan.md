# Plan — A-T6

Người dùng xác nhận Bệnh viện Đa khoa Đông Anh không có file mẫu trình bày; dùng dàn ý đã chốt làm khung. Tên loại thiết kế: nghiên cứu tiến cứu, mô tả, một nhóm, không có nhóm so sánh. Không tạo file mẫu. Giữ số phê duyệt đạo đức để trống. Không sang Phase B.

Phạm vi: `docs/protocol/de-cuong-chi-tiet.md`, `docs/protocol/p2-thiet-ke-chon-mau.md`, chỗ PICO ghi loại thiết kế, README protocol, R6 tại `docs/requirements/thong-tin-can-cung-cap.md` và `.ai/context.md`, file quản lý `.ai/task.md`, `.ai/task-checklist.md`, `.ai/plan.md`, `.ai/roadmap.md`, `.ai/state.yaml`. Giữ `active_phase: A`.

Cổng Phase A theo `docs/requirements/ban-do-phase-a-f.md`: `de-cuong-chi-tiet.md` đã chốt (PICO, thiết kế, chọn/loại, khung biến). A3 yêu cầu tồn tại dàn ý, đủ mục bắt buộc, rồi `phases.A.status=DONE` sau xác nhận. Sau khi ghi hai xác nhận, cổng đủ: dàn ý đã chốt; không còn thiếu mẫu đơn vị vì đơn vị không có file mẫu và dàn ý đã chốt là khung; loại thiết kế đã có tên. Số phê duyệt đạo đức để trống có chủ đích, không chặn cổng. Đánh `phases.A.status=DONE` và `gate_passed: 2026-12-31`. Không mở Phase B.

Không thêm `library.bib`. Không viết chương. Không bịa số đạo đức. Không tạo file mẫu.

Khóa variables / sim / real vẫn `OPEN`. Provenance `locked=false` vì LOCK-SIM chưa khóa.

Agent: A2 (`A2-thiet-ke-chon-mau`) và A3 (`A3-dan-y-de-cuong`). Kiểm tra: `check_state.py`, provenance.
