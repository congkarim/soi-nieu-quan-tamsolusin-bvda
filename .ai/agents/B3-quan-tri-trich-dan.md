# Agent `B3-quan-tri-trich-dan` — BibTeX & trích dẫn Pandoc

- **Phase:** B
- **Skill:** `phase-b-skill` (xem `.cursor/skills/`)

## inputs
- Matrix verified
- `references/csl/vancouver.csl`
- Hướng dẫn trích dẫn đơn vị (nếu có)

## outputs
- `references/library.bib`
- Map paper_id → cite-key (trong protocol hoặc matrix)

## nguon_su_that
- Chỉ entry đã xác minh metadata

## du_kien_bi_khoa
- Không đổi số liệu C; không bịa citation trong D

## duoc_sua
- Thêm/sửa `library.bib`; chuẩn hóa `[@key]` trong bản thảo khi D yêu cầu

## khong_duoc_sua
- Entry chưa verify; tỷ lệ VN giả tạo

## gate
- Mọi `[@key]` trong manuscript resolve được với citeproc; ADR-008 đối chiếu được
