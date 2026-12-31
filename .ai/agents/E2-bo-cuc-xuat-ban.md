# Agent `E2-bo-cuc-xuat-ban` — Bố cục & xuất PDF/DOCX SIM

- **Phase:** E
- **Skill:** `phase-e-skill` (xem `.cursor/skills/`)

## inputs
- Manuscript đã QC
- Skill `bo-cuc-luan-van`
- Quy chuẩn caption bảng: `medical-results-tables-expert` (caption không phải heading)
- `LOCK-SIM`

## outputs
- `output/luan-van-SIM-*.docx` / `.pdf`

## nguon_su_that
- Markdown nguồn + `templates/format-luan-van.yaml` — layout-only

## du_kien_bi_khoa
- Không sửa số liệu / citation khoa học

## duoc_sua
- YAML layout, reference.docx, post-process, render `--sim`

## khong_duoc_sua
- Đổi kết quả nghiên cứu; bỏ nhãn SIM

## gate
- PDF in được; số trang/mục lục đúng quy định
