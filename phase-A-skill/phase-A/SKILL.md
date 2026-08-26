# Skill Phase A: Vấn đề & đề cương

Use when the user works on Phase A (Vấn đề & đề cương) of a medical thesis under AI Project OS v2.

## When to use

PICO, thiết kế, chọn mẫu, dàn ý đề cương chi tiết. Cổng ra: docs/protocol/de-cuong-chi-tiet.md.

## PLAN-FIRST (bắt buộc)

Trước mọi sửa nội dung, nêu ngắn: mục tiêu, phạm vi, ngoài phạm vi, dữ kiện bị khóa, agent hợp đồng sẽ dùng (`.ai/agents/`), cách kiểm tra sau sửa.

## Nguồn sự thật

- Đọc `.ai/state.yaml` — nếu `active_phase` khác A và người dùng chưa xác nhận, **hỏi lại** (ADR-031).
- Đọc hợp đồng agent tương ứng trong `.ai/agents/registry.md`.
- Không bịa số liệu / citation (ADR-002).

## Dữ kiện bị khóa

- Tôn trọng LOCK-VAR / LOCK-SIM / LOCK-REAL (ADR-029). Đổi thượng nguồn → đánh STALE, không im lặng sửa hạ nguồn.
- Bản thảo phải có provenance (ADR-030).

## Agents

Xem `.ai/agents/registry.md` mục Phase A.

## Kiểm tra sau sửa

- `python3 scripts/check_state.py`
- Cập nhật `.ai/task.md` / checklist nếu đang trong task
- Không commit trừ khi người dùng yêu cầu
