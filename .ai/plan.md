# Plan — C-T13

## Mục tiêu

Áp tiêu đề LV-1 đến LV-7 đã duyệt và sửa 12 lỗi trình bày bắt buộc B1–B12. Giữ nguyên số. Không đổi định nghĩa. Không đóng phase C.

## Phạm vi

- Caption, cột, chú thích, đơn vị mm, dấu trừ, n/N trên bộ gọn LV
- Ghi chú xem thử cho khớp caption đã duyệt
- Sinh lại bundle từ CSV đã khóa `sim-v1.3` bằng script phân tích
- Không đổi CSV, dictionary, khóa

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; đổi định nghĩa; đổi số; p-value; so sánh tầng; merge PR; sửa bảng kiểm toán nội bộ 3.1–3.19 ngoài phần script dùng chung nếu không bắt buộc.

## Dữ kiện khóa

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.2` LOCKED
- LOCK-SIM `sim-v1.3` LOCKED, seed `2026123113`, n=20
- LOCK-REAL OPEN
- Binding SIM / `sim-v1.3`

## PLAN-FIRST

Yêu cầu sửa trình bày bảng kết quả. Phase chính: C. Agent: C3 phân tích. Không mở khóa.

Chủ nhiệm đã duyệt:

- Tiêu đề đề xuất trong kiểm toán LV
- Sửa B1–B12, giữ nguyên số

B1: giữ hai KTC trung vị đang hiện trên LV-1; sửa chú thích cho khớp. Không bỏ KTC vì chủ nhiệm chưa chọn bỏ.

B5: giữ một bảng LV-5; tách nghĩa cột `n` và cột số đã ra tích lũy. Không tách bảng vì chủ nhiệm chưa chọn tách.

## Kiểm tra

- `python3 analysis/scripts/analyze_sim_tamsulosin.py`
- inject bộ xem thử
- `check_state.py`, provenance, `check_results_tables.py`
- Checksum CSV và dictionary giữ nguyên
- Số trên LV khớp bản trước, trừ ô trình bày `% = —` trên hàng định lượng
- Phase C vẫn `DOING`
