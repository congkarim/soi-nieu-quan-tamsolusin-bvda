# Roadmap

## Mục tiêu tổng thể

Xây dựng và hoàn thiện luận văn / đề tài nghiên cứu theo AI Project OS **v2.0.0** (mô hình phase A–F), xuất PDF/DOCX sẵn sàng in.

Chi tiết ánh xạ và định tuyến: `docs/requirements/ban-do-phase-a-f.md` (ADR-026).

## Chú giải trạng thái

- Task: `TODO` / `PLANNING` / `DONE` / `VERIFYING` / `DONE` / `HANDOFF` / `BLOCKED` / `WAITING`
- Khóa dữ liệu: `OPEN` / `LOCKED` / `STALE` (xem `.ai/state.yaml`, ADR-029)

### Profile xuất bản (ADR-009 + ADR-030)

- **SIM** (alias `PRE_DATA`): bản in dùng `LOCK-SIM`; số liệu từ bundle sim.
- **REAL** (alias `FINAL_REAL_DATA`): bản nộp dùng `LOCK-REAL`; chỉ sau Phase F.

## Trạng thái hiện tại

- OS: **v2.0.0** — template sạch, chưa gắn đề tài cụ thể.
- `active_phase` trong `.ai/state.yaml`: **null** (agent phải hỏi trước khi làm việc nội dung — ADR-031).
- Phase A–F: đều `TODO` (bootstrap template = chuẩn bị A).

## Bảng các phase

| Phase | Tên | Trạng thái |
| --- | --- | --- |
| A | Vấn đề & đề cương | `TODO` |
| B | Tài liệu & trích dẫn | `TODO` |
| C | Biến số & dữ liệu | `TODO` |
| D | Viết chương (.md) | `TODO` |
| E | Đóng gói bản SIM | `TODO` |
| F | Dữ liệu thật | `TODO` (chỉ khi có data thật) |

## Task khởi tạo template (OS)

| ID | Task | Trạng thái |
| --- | --- | --- |
| OS-T1 | Back-port khung + ADR-026…031 + state/agents/skills | `DONE` / `HANDOFF` |
| OS-T2 | Smoke test build SIM stub | `DONE` |
| OS-T3 | Chốt ADR-032 + đồng bộ onboarding OS v2 trước clone đề tài mới | `DONE` / `HANDOFF` |

## Nhật ký

- `2026-08-26`: Chuyển roadmap sang mô hình A–F (ADR-026); giữ pipeline MD→DOCX→PDF.
- `2026-12-31`: OS-T3 — chốt ADR-032, đồng bộ onboarding A–F, sẵn sàng clone đề tài mới sang thư mục riêng.
