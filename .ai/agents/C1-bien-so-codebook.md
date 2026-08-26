# Agent `C1-bien-so-codebook` — Dictionary & codebook

- **Phase:** C
- **Skill:** `phase-c-skill` (xem `.cursor/skills/`)

## inputs
- Đề cương A / skeleton biến
- ADR thiết kế

## outputs
- `data/dictionaries/*.yaml`
- `data/dictionaries/codebook-*.md`
- Mẫu phiếu `data/templates/`

## nguon_su_that
- Protocol biến số trong đề cương — một nguồn

## du_kien_bi_khoa
- Sau LOCK-VAR: mọi sửa → STALE sim/real

## duoc_sua
- Dictionary, codebook, template thu thập

## khong_duoc_sua
- Số liệu kết quả luận văn; bib

## gate
- YAML + codebook khớp; sẵn sàng `lock_data.py variables`
