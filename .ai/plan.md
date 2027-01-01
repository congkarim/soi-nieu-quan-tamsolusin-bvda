# Plan — C-T14

## Mục tiêu

Áp bảy tiêu đề rút gọn chủ nhiệm đã duyệt lên bộ bảng xem thử LV-1 đến LV-7. Giữ nguyên số đã có. Không điền số cho bên sỏi, creatinin và số lần đặt Voltaren vì `sim-v1.3` chưa có cột. Phase C vẫn `DOING`.

## Phạm vi

- Caption LV trong script phân tích, bundle `sim-v1.3`, `results.json`, báo cáo và bộ xem thử
- Ghi chú xem thử: ba nhóm biến đã chốt nhưng chưa có cột, không điền số
- Không đổi CSV, dictionary, khóa

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; mở khóa; thêm định nghĩa vào đề cương; sinh SIM mới; đổi số; p-value; merge PR.

## Dữ kiện khóa

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.2` LOCKED
- LOCK-SIM `sim-v1.3` LOCKED, seed `2026123113`, n=20
- LOCK-REAL OPEN
- Binding SIM / `sim-v1.3`

## PLAN-FIRST

Yêu cầu sửa tiêu đề bảng kết quả. Phase chính: C. Agent: C3 phân tích. Không mở khóa.

Chủ nhiệm đã duyệt bảy tiêu đề rút gọn:

- LV-1. Đặc điểm người bệnh và sỏi niệu quản đoạn xa lúc chọn vào nghiên cứu
- LV-2. Kích thước sỏi niệu quản đoạn xa trên cắt lớp vi tính
- LV-3. Dùng tamsulosin và số lần đặt Voltaren trong thời gian điều trị
- LV-4. Tỷ lệ đào thải sỏi niệu quản đoạn xa
- LV-5. Thời gian đào thải sỏi niệu quản đoạn xa
- LV-6. Vị trí và kích thước sỏi còn lại khi chưa đào thải được
- LV-7. Thời gian theo dõi đến ngày cắt lớp vi tính đánh giá kết quả

Biến đã chốt nhưng chưa có trên `sim-v1.3`: bên sỏi trái hoặc phải; creatinin µmol/L lúc chọn và ngày CT kết cục; số lần đặt Voltaren 100 mg hậu môn. Không điền số. Việc còn lại: mở khóa, thêm định nghĩa, sinh SIM mới có nhãn, khóa lại.

## Kiểm tra

- `python3 analysis/scripts/analyze_sim_tamsulosin.py`
- inject bộ xem thử
- `check_state.py`, provenance, `check_results_tables.py`
- Checksum CSV và dictionary giữ nguyên
- Thân bảng LV khớp bản trước, chỉ đổi caption
- Phase C vẫn `DOING`
