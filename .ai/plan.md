# Plan — C-T16

## Mục tiêu

Triển khai kế hoạch đã duyệt để làm lại bộ biến và bảng kết quả: đổi thuật ngữ "đào thải sỏi", cập nhật biến kỹ thuật, sinh `sim-v1.5`, khóa lại LOCK-VAR `var-v1.4` và LOCK-SIM `sim-v1.5`, làm lại LV-1 đến LV-7 bộ gọn. Giữ `sim-v1.3` và `sim-v1.4`. Phase C vẫn `DOING`.

## Phạm vi

- Đề cương: sỏi hai bên là tiêu chuẩn loại; Voltaren 100 mg đặt hậu môn; lần thứ 3 trong ngày thì chuyển ngoại khoa; creatinin µmol/L lúc chọn và ngày CT kết cục, không đặt ngưỡng suy thận
- Dictionary, codebook, phiếu thu thập
- Script sinh SIM và script phân tích
- Bundle mới `analysis/outputs/sim-v1.5/` và bộ xem thử LV-1 đến LV-7
- Giữ CSV `sim-v1.0` đến `sim-v1.4`

## Ngoài phạm vi

Đóng phase C; mở D/E; viết chương; dữ liệu thật; p-value; ngưỡng suy thận; merge PR.

## Dữ kiện khóa lúc bắt đầu

- `active_phase` C; Phase C `DOING`
- LOCK-VAR `var-v1.3`; LOCK-SIM `sim-v1.4`; LOCK-REAL OPEN
- Binding SIM / `sim-v1.4`

## PLAN-FIRST

Phase chính: C. Agent: C1 dictionary, C2 sinh SIM, C4 khóa, C3 phân tích.

Định nghĩa đã chốt:

- Bên sỏi chỉ trái hoặc phải trên CT lúc chọn. Không nhận sỏi hai bên. LV-1.
- Creatinin µmol/L lúc chọn vào LV-1. Creatinin ngày CT kết cục trình bày cùng LV-7. Không bịa ngưỡng suy thận.
- Voltaren 100 mg đặt hậu môn, tối đa 2 lần mỗi ngày. Lần thứ 3 trong ngày thì chuyển ngoại khoa. Đếm số lần đặt từ ngày bắt đầu tamsulosin đến ngày CT kết cục, hoặc ngày dừng thuốc nếu chuyển ngoại khoa. LV-3.
- Giữ `dung_giam_dau_khi_dau` và `dung_thuoc_ho_tro_dao_thai_soi_khac`.
- Bỏ hàng tiêu chuẩn chọn/loại khỏi LV-3 bộ gọn; giữ trong bảng kiểm toán nội bộ.

SIM: seed mới `2027010105`, n=20 không phải cỡ mẫu, mọi dòng nhãn SIM. Bản SIM thực hành không đưa người sỏi hai bên và không đưa lần đặt thứ 3; các hàng đó bằng 0. Xác suất sinh chỉ để thực hành cột.

## Kiểm tra

- Checksum `sim-v1.4` giữ nguyên
- `check_state.py`, provenance, `check_results_tables.py`
- Bộ xem thử LV dùng `sim-v1.5`, nhãn SIM, bảy tiêu đề đã duyệt
