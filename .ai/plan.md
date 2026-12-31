# Plan — C-T8

## Mục tiêu

Bổ sung nghiệm thu C-T7 theo chủ nhiệm: nhận xét khoa học đủ 18 bảng bằng token; DOCX nghiệm thu đủ 18 bảng và nhận xét; Bảng 3.2 hiện KTC 95% trung vị cỡ sỏi; giữ trung vị cỡ sỏi chỉ khi hình hai đỉnh đã lưu, ghi chú thích chờ xác nhận.

## Phạm vi

- Token `results.json` đủ cho nhận xét 18 bảng
- Bảng 3.2 thêm cột KTC 95% cho trung vị toàn mẫu; không gắn KTC tầng
- File nhận xét token `analysis/reports/C-T8-nhan-xet-18-bang.md`
- DOCX nghiệm thu SIM đủ 18 bảng, không phải bản nộp
- Cập nhật `check_results_tables.py` để kiểm nhận xét đủ bảng
- Báo cáo C-T8; file quản lý `.ai/`

## Ngoài phạm vi

Viết chương luận văn; mở Phase D/E; sửa CSV hoặc dictionary; p-value; so sánh tầng; đổi số tay; mở Phase A.

## Dữ kiện khóa

- LOCK-VAR `var-v1.0`, sha256 `a4197cabeb95e60636034d1c45cd31cdf5f08a6b8fa4558d1bd828da87bce230`
- LOCK-SIM `sim-v1.0`, n=20, seed 20261231, sha256 `f5ce3759bb3fb58c96e770cdf529d5c2e286007cf7991651de0de8ea52318259`
- Một nhóm mô tả. Không kiểm định so sánh. KTC không so sánh tầng.
- Cỡ sỏi toàn mẫu dùng trung vị vì `hinh-phan-bo-co0.png` có hai đỉnh; chờ chủ nhiệm xác nhận.

## PLAN-FIRST

Phase chính: C. Agent: C3. Không mở D/E. Không sửa dữ liệu gốc. Không gõ số tay trong nhận xét.

## Kiểm tra

Checksum không đổi. `check_results_tables.py` PASS. Inject dry-run nhận xét 18 bảng PASS. `check_state.py` PASS. Provenance PASS. DOCX đủ 18 caption, không Heading, có SIM. Symlink skill trỏ đúng `SKILL.md`.

## Kết quả C-T8

Đã triển khai. Phase C vẫn `DOING`. Không mở D/E. Không sửa CSV/dictionary. Số trong bundle là SIM. Trung vị cỡ sỏi giữ vì hình hai đỉnh, chờ chủ nhiệm xác nhận.

