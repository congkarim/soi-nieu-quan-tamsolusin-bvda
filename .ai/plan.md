# Plan — C-T5

## Mục tiêu

Dựng lại trình bày kết quả mô phỏng vì bộ 4 bảng C-T4 quá nông. Ít nhất 15 bảng hẹp từ CSV đã khóa.

## Phạm vi

Script analyze, bundle `analysis/outputs/sim-v1.0/`, báo cáo `analysis/reports/C-T5-bang-ket-qua-sim.md`, file quản lý `.ai/`. Hình chỉ cập nhật khi cần khớp bảng mới về giảm đau và sỏi ra sớm.

## Ngoài phạm vi

Viết chương; p-value; dữ liệu thật; sửa CSV/dictionary đã khóa; biến ngoài protocol.

## Dữ kiện khóa

LOCK-VAR `var-v1.0`. LOCK-SIM `sim-v1.0`, n=20, seed 20261231. Kế hoạch thống kê mô tả đã xác nhận. Tầng tuổi 19–40 / 41–60 / ≥61, cỡ <5 mm / 5–<10 mm, giới nam/nữ, số ngày ≤14 / 15–30 chỉ vì bản SIM có dòng ở mỗi tầng.

## Agent

C3.

## Kiểm tra

Checksum CSV khớp LOCK-SIM. Có ≥15 bảng, mỗi bảng gắn nhãn SIM. Không p-value. `check_state.py` PASS. Provenance PASS.
