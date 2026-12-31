# Checklist — B-T3

- [x] Fetch `origin/main`; xác nhận HEAD `6dc7ccd4c6684874db212eb448cce2e26a0c936a`
- [x] Giữ `active_phase: B`, `phases.B.status=DOING`; không đánh cổng B
- [x] Mở MEDLINE đủ 30 PMID pending sau B-T2
- [x] Chỉ thêm BibTeX đã xác minh và liên quan; không bịa DOI
- [x] Không trích toàn văn Việt Nam chưa xác minh
- [x] Cập nhật source-log, matrix, gap; không viết chương
- [x] Không sang Phase C; khóa vẫn `OPEN`
- [x] `check_state.py` + `stamp_provenance.py --check`
- [ ] Commit `[B-T3] Xác minh các bản ghi MEDLINE còn lại`; push `main` không force
