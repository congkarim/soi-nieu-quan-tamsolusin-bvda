# Checklist — C-T3

- [x] Fetch `origin/main`; xác nhận HEAD `64a6b3e3b142b0b2ef6bdc3b0162130551d81ded`
- [x] Xác nhận `LOCK-VAR` vẫn `LOCKED` và checksum khớp
- [x] Sinh CSV SIM từ dictionary đã khóa; mọi dòng nhãn `SIM`
- [x] Khóa `LOCK-SIM` vì schema khớp và CSV tái lập được
- [x] Không bịa dữ liệu thật; không viết chương; không ghi tỷ lệ SIM như kết quả thật
- [x] `check_state.py` + `stamp_provenance.py --check`
- [x] Commit `[C-T3] Khóa dữ liệu mô phỏng`; push `main` không force
