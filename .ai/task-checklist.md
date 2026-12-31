# Checklist — A-T6

- [x] Ghi nhận đơn vị không có file mẫu trình bày; dùng dàn ý đã chốt làm khung; không tạo file mẫu
- [x] Ghi R6 và protocol: không có file mẫu; khung là dàn ý đã chốt
- [x] Chốt tên loại thiết kế: nghiên cứu tiến cứu, mô tả, một nhóm, không có nhóm so sánh
- [x] Giữ số phê duyệt đạo đức để trống có chủ đích; không bịa số
- [x] Kiểm cổng Phase A theo `docs/requirements/ban-do-phase-a-f.md`; cổng đủ thì đánh `phases.A.status=DONE` và ghi `gate_passed`
- [x] Không sang Phase B; `active_phase: A`, B–F `TODO`, khóa `OPEN`
- [x] `check_state.py` + `stamp_provenance.py --check`
- [x] Commit `[A-T6] Ghi nhận không có mẫu đơn vị và chốt tên thiết kế`; push `main` không force
