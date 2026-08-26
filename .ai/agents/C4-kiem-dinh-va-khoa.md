# Agent `C4-kiem-dinh-va-khoa` — Kiểm định & khóa 3 tầng

- **Phase:** C
- **Skill:** `phase-c-skill` (xem `.cursor/skills/`)

## inputs
- Dictionary, CSV, results bundle
- `scripts/lock_data.py` / `check_state.py`

## outputs
- Cập nhật `.ai/state.yaml` locks
- Ghi checksum sha256

## nguon_su_that
- Checksum file thực tế trên đĩa

## du_kien_bi_khoa
- Không LOCK khi schema/depends_on fail

## duoc_sua
- Chạy lock/unlock; đánh STALE khi thượng nguồn đổi

## khong_duoc_sua
- Sửa nội dung khoa học để 'cho qua' gate

## gate
- `LOCK-VAR` rồi `LOCK-SIM` (và `LOCK-REAL` khi F); `check_state.py` PASS
