# Skill Phase E: Đóng gói bản SIM

Use when the user works on Phase E (Đóng gói bản SIM) of a medical thesis under AI Project OS v2.

## When to use

QC, bố cục, xuất PDF/DOCX profile SIM.

QC bảng: `scripts/check_results_tables.py` và skill `medical-results-tables-expert`. Layout vẫn theo `bo-cuc-luan-van`. Không mở Phase E chỉ vì có DOCX nghiệm thu bảng.

## PLAN-FIRST (bắt buộc)

Trước mọi sửa nội dung, nêu ngắn: mục tiêu, phạm vi, ngoài phạm vi, dữ kiện bị khóa, agent hợp đồng sẽ dùng (`.ai/agents/`), cách kiểm tra sau sửa.

## Nguồn sự thật

- Đọc `.ai/state.yaml` — nếu `active_phase` khác E và người dùng chưa xác nhận, **hỏi lại** (ADR-031).
- Đọc hợp đồng agent tương ứng trong `.ai/agents/registry.md`.
- Không bịa số liệu / citation (ADR-002).

## Dữ kiện bị khóa

- Tôn trọng LOCK-VAR / LOCK-SIM / LOCK-REAL (ADR-029). Đổi thượng nguồn → đánh STALE, không im lặng sửa hạ nguồn.
- Bản thảo phải có provenance (ADR-030).

## Agents

Xem `.ai/agents/registry.md` mục Phase E.

## Kiểm tra sau sửa

- `python3 scripts/check_state.py`
- Cập nhật `.ai/task.md` / checklist nếu đang trong task
- Không commit trừ khi người dùng yêu cầu
