# Checklist — B-T1

- [x] Xác nhận cổng Phase A đã đủ trên `origin/main` (`d14f73e`); đọc đề cương đã khóa
- [x] Mở Phase B: `active_phase: B`, `phases.B.status=DOING`; không đánh cổng B
- [x] Đóng băng chiến lược tìm theo PICO đã khóa
- [x] Tìm và mở lại nguồn, gồm EAU 2026; ghi search log có ngày/backend/số kết quả
- [x] Chỉ thêm BibTeX đã xác minh; mục chưa đủ ghi `CHƯA XÁC MINH` / `pending`
- [x] Điền matrix + gap có điều kiện; không viết chương
- [x] Không sang Phase C; khóa vẫn `OPEN`
- [x] `check_state.py` + `stamp_provenance.py --check`
- [x] Commit `[B-T1] Khởi động tài liệu và trích dẫn đã xác minh`; push `main` không force
