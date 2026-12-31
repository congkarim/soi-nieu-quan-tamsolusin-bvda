# Checklist — B-T4

- [x] Fetch `origin/main`; xác nhận HEAD `4910a1bc190e12e3284cb1bb88fa97ab2464a45a`
- [x] Giữ `active_phase: B`, `phases.B.status=DOING`
- [x] Ghi quyết định bỏ qua toàn văn tiếng Việt chưa lấy được vào source-log và gap
- [x] Không trích toàn văn chưa xác minh; gỡ bib các entry chỉ có danh mục/mục lục
- [x] Chỉ dùng nguồn đã xác minh; cập nhật matrix và gap
- [x] Kiểm tra cổng B; để mở vì ADR-008 chưa đạt
- [x] Không viết chương; không sang Phase C; khóa vẫn `OPEN`
- [x] `check_state.py` + `stamp_provenance.py --check`
- [ ] Commit `[B-T4] Bỏ qua toàn văn tiếng Việt chưa lấy được`; push `main` không force
