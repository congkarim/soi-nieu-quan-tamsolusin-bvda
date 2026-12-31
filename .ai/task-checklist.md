# Checklist — B-T2

- [x] Fetch `origin/main`; xác nhận HEAD `963726f4fb66d000d00b8928a7524db963d65f8a`
- [x] Giữ `active_phase: B`, `phases.B.status=DOING`; không đánh cổng B
- [x] Chạy lại S1/S2; sàng đủ 90 và 28 PMID; ghi source-log
- [x] Thử lại toàn văn pending; chỉ mở nếu trang mở được
- [x] Chỉ thêm BibTeX đã mở và xác minh; mục chưa đủ ghi `CHƯA XÁC MINH` / `pending`
- [x] Cập nhật matrix + gap có điều kiện; không viết chương
- [x] Không sang Phase C; khóa vẫn `OPEN`
- [x] `check_state.py` + `stamp_provenance.py --check`
- [x] Commit `[B-T2] Sàng tiếp tài liệu đã xác minh`; push `main` không force
