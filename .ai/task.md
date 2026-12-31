# Task hiện tại

## ID

`A-T1`

## Phase

A — Vấn đề & đề cương

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Bootstrap đề tài mới từ template: clone sang thư mục riêng, gỡ remote template, điền thông tin đã xác nhận, mở Phase A, smoke SIM stub.

## Kết quả

- Clone template sang `/agent/repos/soi-nieu-quan-tamsolusin-bvda`; gỡ remote `origin`.
- Điền R1, R2, R4 (tên tạm), R5, R7 (địa điểm); R11 giữ Python mặc định. Ô chưa biết giữ TODO.
- Cập nhật `.ai/context.md`, `start.md`, stub bìa (cơ quan + tên đề tài).
- `.ai/state.yaml`: `active_phase: A`, phase A `DOING`, B–F `TODO`, khóa `OPEN`.
- `python3 scripts/check_state.py`: PASS.
- `python3 scripts/stamp_provenance.py --check`: PASS (32 files) sau khi stamp lại `phase=A`.
- `./scripts/render-luan-van.sh --sim --pdf`: DONE; PDF stub có tên đề tài và BV Đông Anh; chủ nhiệm / thành viên / năm còn TODO.
- Grep leftover đề tài cũ trên manuscript / pipeline vận hành: không còn TVB / thoát vị / Nguyễn Chúc / DOT-2026 / data_sim / 455-QD / 38 BN / FREEZE-2026. Không có xlsx/csv. PDF track: quy định / tạp chí trong `templates/`.

## Ngoài phạm vi

- Viết chương luận văn.
- Tìm / thêm tài liệu khoa học, PICO đầy đủ, thiết kế chọn mẫu.
- Bịa cỡ mẫu, tỷ lệ, p-value, citation, thời gian nghiên cứu, thành viên nhóm.
- Copy nội dung từ đề tài cũ.
- Tạo remote GitHub.

## Việc tiếp theo

- A-T2: xác nhận R3 / R4b / R7 thời gian / R6 / R8–R9 còn thiếu, rồi mới vào vấn đề / PICO (vẫn Phase A). Chưa sang B/C.
