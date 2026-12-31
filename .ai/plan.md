# Plan — C-T7

## Mục tiêu

Nâng năng lực bảng kết quả trên khung hiện có. Chủ nhiệm xác nhận `add_ci`: giữ một nhóm, không kiểm định so sánh, không p-value, không hồi quy, không Kaplan–Meier. Được thêm KTC 95% cho một tỷ lệ hoặc một trung vị, không dùng để so sánh tầng. KTC một tỷ lệ dùng phương pháp phù hợp n nhỏ, ghi tên phương pháp ở chú thích. Không mở Phase A.

## Phạm vi

- Skill `medical-results-tables-expert` (một lõi + symlink)
- Quy chuẩn bảng trong skill
- Script `analysis/scripts/analyze_sim_tamsulosin.py` và thư viện mô tả dùng chung
- Bundle `analysis/outputs/sim-v1.0/` (bảng, hình phân phối, `results.json`)
- Template Markdown bảng; chỉnh `scripts/format_docx.py` và `scripts/inject_results.py`
- Script `scripts/check_results_tables.py`
- Báo cáo C-T7, nhận xét mẫu bằng token, DOCX nghiệm thu SIM (không phải bản nộp)
- ADR KTC trong `.ai/decisions.md`
- File quản lý `.ai/` và trỏ skill phase C/D/E

## Ngoài phạm vi

Viết chương luận văn; mở Phase D/E; dữ liệu thật; mở khóa; sửa CSV hoặc dictionary; kiểm định so sánh; p-value; hồi quy; Kaplan–Meier; KTC so sánh tầng; sửa protocol Phase A.

## Dữ kiện khóa

- LOCK-VAR `var-v1.0`, sha256 `a4197cabeb95e60636034d1c45cd31cdf5f08a6b8fa4558d1bd828da87bce230`
- LOCK-SIM `sim-v1.0`, n=20, seed 20261231, sha256 `f5ce3759bb3fb58c96e770cdf529d5c2e286007cf7991651de0de8ea52318259`
- Một nhóm mô tả. Số lượng và tỷ lệ. TB±ĐLC hoặc trung vị nếu biểu đồ lệch.
- KTC 95%: Wilson cho một tỷ lệ; khoảng nhị thức thống kê thứ tự cho một trung vị.
- Làm tròn một chữ số thập phân, nửa lên.
- Nhóm tuổi 19–40 / 41–60 / ≥61 và ngưỡng cỡ dưới 5 mm chỉ là cách trình bày, không phải biến khóa mới.
- Giữ 18 bảng cắt tầng C-T6 như đếm mô tả, mẫu số rõ, chú thích không so sánh.

## PLAN-FIRST

Phase chính: C. Agent: C3. Không mở D/E. Không sửa dữ liệu gốc.

## Kiểm tra

Checksum CSV/dictionary không đổi. Script tái tạo bảng từ CSV. `check_results_tables.py` PASS. Không p-value. KTC chỉ một tỷ lệ hoặc một trung vị toàn nhóm liên quan. `check_state.py` PASS. Provenance PASS. DOCX nghiệm thu gắn nhãn SIM.

## Kết quả C-T7

Đã triển khai. Phase C vẫn `DOING`. Không mở D/E. Không sửa CSV/dictionary. Số trong bundle là SIM.

