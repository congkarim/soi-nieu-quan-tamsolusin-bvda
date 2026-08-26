# Agent `E3-dong-goi-luu-tru` — Đóng gói & lưu trữ

- **Phase:** E
- **Skill:** `phase-e-skill` (xem `.cursor/skills/`)

## inputs
- Bản PDF/DOCX đã duyệt
- state.yaml

## outputs
- Gói nộp / checksum / ghi chú phiên bản trong docs hoặc output README

## nguon_su_that
- File output đã build + `data_version` trong state

## du_kien_bi_khoa
- Không thay manuscript sau khi đóng gói mà không tăng version

## duoc_sua
- Đóng gói, ghi nhận phiên bản, hướng dẫn in

## khong_duoc_sua
- Phase F nhầm vào gói SIM

## gate
- Có checklist lưu trữ; người dùng xác nhận bản in SIM
