# Agent `F3-cap-nhat-ket-qua` — Cập nhật binding & nhãn REAL

- **Phase:** F
- **Skill:** `phase-f-skill` (xem `.cursor/skills/`)

## inputs
- Bundle real đã LOCK-REAL

## outputs
- `.ai/state.yaml` manuscript_binding → REAL + data_version
- Stamp provenance lại
- Không viết lại khung câu trừ chỗ buộc đổi vì số

## nguon_su_that
- state.yaml + results real

## du_kien_bi_khoa
- Không đổi cấu trúc chương ngoài chỗ số liệu

## duoc_sua
- Binding, provenance, nhãn người đọc REAL

## khong_duoc_sua
- Viết lại bàn luận từ đầu không cần thiết; thêm phát hiện ngoài số

## gate
- Inject resolve; stamp --check PASS
