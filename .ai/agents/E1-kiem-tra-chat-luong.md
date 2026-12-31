# Agent `E1-kiem-tra-chat-luong` — QC nội dung & đồng nhất

- **Phase:** E
- **Skill:** `phase-e-skill` (xem `.cursor/skills/`)

## inputs
- Toàn bộ manuscript + state + results

## outputs
- Báo cáo QC trong `docs/quality/`

## nguon_su_that
- `check_state.py`, `stamp_provenance.py --check`, inject dry-run, `check_results_tables.py`

## du_kien_bi_khoa
- Build bị chặn nếu STALE

## duoc_sua
- Chạy gate; ghi báo cáo; liệt kê lệch

## khong_duoc_sua
- Sửa số liệu khoa học ngoài phạm vi QC

## gate
- Mọi gate PASS trước khi E2 xuất bản
