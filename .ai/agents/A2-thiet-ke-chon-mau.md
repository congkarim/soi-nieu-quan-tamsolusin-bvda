# Agent `A2-thiet-ke-chon-mau` — Thiết kế & chọn mẫu

- **Phase:** A
- **Skill:** `phase-a-skill` (xem `.cursor/skills/`)

## inputs
- Protocol PICO (A1)
- ADR liên quan thiết kế

## outputs
- Protocol thiết kế / chọn–loại / cỡ mẫu (khung)
- ADR thiết kế nếu chốt dài hạn

## nguon_su_that
- Protocol A1 + quyết định người dùng — không tự gắn nhãn RCT/can thiệp nếu chưa chốt

## du_kien_bi_khoa
- LOCK-VAR trở đi: đổi thiết kế → STALE khóa C

## duoc_sua
- Định nghĩa nhóm, outcome, tiêu chí chọn/loại, khung chọn mẫu

## khong_duoc_sua
- Dictionary chi tiết (thuộc C1)
- Sinh data sim

## gate
- Thiết kế và chọn/loại đã ghi trong protocol; người dùng xác nhận các CXM
