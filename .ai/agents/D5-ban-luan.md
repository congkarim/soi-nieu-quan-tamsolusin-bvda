# Agent `D5-ban-luan` — Viết Bàn luận

- **Phase:** D
- **Skill:** `phase-d-skill` (xem `.cursor/skills/`)

## inputs
- results bundle (số)
- evidence-matrix (so sánh y văn)

## outputs
- `manuscript/chapters/05-ban-luan.md`

## nguon_su_that
- Số từ results.json; so sánh chỉ từ matrix/bib

## du_kien_bi_khoa
- Cấm kết luận vượt dữ liệu (đặc biệt khi profile SIM)

## duoc_sua
- Lập luận bàn luận; hạn chế; điểm mạnh/yếu

## khong_duoc_sua
- Đổi phương pháp/thiết kế; thêm citation ngoài bib

## gate
- Có mục bàn luận đủ khung; nhãn thận trọng với SIM
