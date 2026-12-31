# Plan — C-T6

## Mục tiêu

Làm lại trình bày kết quả mô phỏng vì C-T5 chưa đạt: bảng quá mỏng, lặp số, một số không phải kết quả. Dựng tối thiểu 18 bảng đủ dày từ CSV đã khóa.

## Phạm vi

- Script `analysis/scripts/analyze_sim_tamsulosin.py`
- Bundle `analysis/outputs/sim-v1.0/`
- Báo cáo `analysis/reports/C-T6-bang-ket-qua-sim.md`
- File quản lý `.ai/` (`task.md`, `task-checklist.md`, `plan.md`, `roadmap.md`, `context.md`)
- Hình chỉ cập nhật khi cần khớp bảng mới

## Ngoài phạm vi

Viết chương; kiểm định; p-value; khoảng tin cậy so sánh; dữ liệu thật; mở khóa; sửa CSV hoặc dictionary; biến ngoài `var-v1.0`.

## Dữ kiện khóa

- LOCK-VAR `var-v1.0`, sha256 `a4197cabeb95e60636034d1c45cd31cdf5f08a6b8fa4558d1bd828da87bce230`
- LOCK-SIM `sim-v1.0`, n=20, seed 20261231, sha256 `f5ce3759bb3fb58c96e770cdf529d5c2e286007cf7991651de0de8ea52318259`
- Thống kê mô tả đã xác nhận: số lượng và tỷ lệ; TB±ĐLC hoặc trung vị (khoảng tứ phân vị) nếu biểu đồ lệch; không kiểm định

## Bảng sẽ dựng

Mỗi bảng đứng một mình: nhiều chỉ số hoặc nhiều tầng, cột n và %, mẫu số rõ. Tiêu đề dạng `Bảng 3.x. …`, không gắn SIM vào tiêu đề. Chú thích dưới bảng: SIM, n=20 không phải cỡ mẫu nghiên cứu, không kiểm định, không dùng để kết luận. Số thập phân dùng dấu phẩy.

1. Đặc điểm tuổi và giới
2. Cỡ sỏi lúc chọn, gồm phân tầng dưới 5 mm và từ 5 đến dưới 10 mm
3. Tuổi và cỡ sỏi lúc chọn theo giới
4. Tuổi và cỡ sỏi lúc chọn theo nhóm tuổi
5. Tuân thủ tiêu chuẩn chọn, tiêu chuẩn loại và cách dùng thuốc — một bảng
6. Dùng giảm đau khi đau
7. Sỏi đã ra trong 1 tháng
8. Sỏi đã ra theo nhóm tuổi
9. Sỏi đã ra theo giới
10. Sỏi đã ra theo tầng cỡ sỏi
11. Sỏi đã ra theo dùng giảm đau
12. Cỡ sỏi lúc chọn ở nhóm đã ra và nhóm chưa ra
13. Số ngày đến khi sỏi ra, chung và theo tầng cỡ
14. Phân bố thời điểm sỏi ra theo mốc tích lũy đến ngày 7, 14, 21 và 30
15. Sỏi chưa ra: vị trí còn lại và thay đổi đoạn — một bảng
16. Cỡ sỏi và thay đổi cỡ khi chưa ra, chung và theo vị trí còn lại
17. Kết cục theo tầng cỡ sỏi: đã ra, còn đoạn xa, chuyển đoạn gần
18. Khoảng theo dõi từ lúc bắt đầu thuốc đến khi sỏi ra hoặc đến ngày CT

Nhóm tuổi dùng 19–40, 41–60 và ≥61 năm vì bản SIM có dòng ở mỗi nhóm. Tầng cỡ dưới 5 mm và từ 5 đến dưới 10 mm vì cả hai tầng đều có dòng. Không tách bảng chỉ để đủ số lượng. Không lặp bảng vị trí còn lại với bảng đổi đoạn vì lúc chọn sỏi đều đoạn xa nên hai biến trùng phân bố — gộp một bảng.

## Agent

C3.

## Kiểm tra

Checksum CSV khớp LOCK-SIM. Script tái tạo bảng từ CSV. Có đủ 18 bảng theo danh mục trên. Không bảng kết quả nào chỉ còn 20/20, trừ bảng tuân thủ đã yêu cầu gộp. Không hai bảng trùng nội dung. Dấu phẩy thập phân. Không p-value. `check_state.py` PASS. Provenance PASS.
