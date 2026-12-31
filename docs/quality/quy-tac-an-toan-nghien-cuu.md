<!-- provenance: phase=C profile=SIM data_version=sim-v1.1 locked=true synced=2026-12-31 -->
# Quy tắc an toàn nghiên cứu

Áp dụng cho dự án luận văn / đề tài nghiên cứu y khoa dùng khung AI Project OS.  
Bổ sung chi tiết cho ADR-002 / ADR-005 và `AGENTS.md`.  
Không thay thế quy định pháp lý / đạo đức của cơ quan thực hiện.

## 1. Nguyên tắc cốt lõi

1. **Không bịa** số liệu, kết quả, p-value, bảng thống kê, tài liệu tham khảo, DOI/PMID, kết luận.
2. **Dữ liệu gốc bất biến**: không sửa file raw tại chỗ; mọi làm sạch tạo bản dẫn xuất + nhật ký.
3. **Không commit định danh** người bệnh vào Git.
4. **Không tải** dữ liệu nghiên cứu lên dịch vụ bên ngoài nếu chưa được chủ nhiệm đề tài cho phép rõ.
5. Thông tin thiếu đánh dấu `TODO: Cần người dùng cung cấp` hoặc `CHƯA XÁC MINH`.

## 2. Pipeline dữ liệu (Phase C — ADR-029)

1. Chốt bộ biến số → khóa `LOCK-VAR` (checksum dictionary).
2. Biên soạn **data sim** → khóa `LOCK-SIM` → đưa vào luận văn profile SIM khi người dùng xác nhận.
3. Khi người dùng gửi **data thật** và thông báo → khóa `LOCK-REAL` → chỉ điền lại kết quả (Phase F); không viết lại khung.

**Git:** data sim và data thật **không commit** đến khi có task cho phép bản đã ẩn danh. Bảng/hình trong luận văn xuất từ script Python → bundle `analysis/outputs/<data_version>/` → inject vào Markdown.

## 3. Phân loại dữ liệu

| Loại | Ví dụ | Được phép trong Git? |
| --- | --- | --- |
| Raw / có định danh | Export HIS, Excel có họ tên/ngày sinh đầy đủ/SĐT/địa chỉ/số hồ sơ gốc, ảnh có khuôn mặt, DICOM | **Không** (`data/raw/`, `data/sensitive/`) |
| Data sim | Bộ mô phỏng sau khi chốt biến số | **Không** (`data/sim/`) trừ README |
| Interim đang làm sạch | Bản trung gian còn mã định danh nội bộ dễ truy vết ra cá nhân | **Không** (mặc định ignore) |
| Processed đã ẩn danh | Dataset phân tích chỉ còn mã nghiên cứu | Chỉ khi task cho phép và đã kiểm tra |
| Dictionary / codebook | Tên biến, mã hóa, không có dòng bệnh nhân | Có |
| Kết quả tổng hợp / results bundle | `results.json`, bảng Markdown theo `data_version` | Có khi đã QC |
| Phụ lục danh sách BN | Không họ tên đầy đủ; mã hồ sơ; có xác nhận cơ sở | Chỉ bản đã ẩn danh |

## 4. Quy tắc ẩn danh tối thiểu

Loại hoặc mã hóa: họ tên; ngày sinh đầy đủ; địa chỉ chi tiết, SĐT, CCCD; số hồ sơ gốc → mã nghiên cứu; ảnh nhận dạng / DICOM.

File mapping mã nghiên cứu ↔ mã hồ sơ gốc: lưu ngoài Git.

## 5. Lưu trữ và sao lưu

- Raw: chỉ trên môi trường được cơ quan/chủ nhiệm cho phép.
- Sao lưu raw không đẩy lên Git remote công khai.

## 6. Checklist trước mỗi commit liên quan dữ liệu / phụ lục

- [ ] Không có họ tên, SĐT, địa chỉ, ngày sinh đầy đủ của BN trong diff.
- [ ] Không stage `data/raw/`, `data/sensitive/`, `data/sim/*.csv`, file dữ liệu chưa được duyệt.
- [ ] Không dùng `git add .`.
- [ ] Phụ lục danh sách BN (nếu có) đã bỏ họ tên đầy đủ.
- [ ] Không có ảnh khuôn mặt / DICOM trong commit.

## 7. Vai trò

| Vai trò | Trách nhiệm an toàn dữ liệu |
| --- | --- |
| Chủ nhiệm đề tài | Quyết định cho phép dùng/chia sẻ dữ liệu; xác nhận bản ẩn danh |
| Thành viên nhóm | Tuân thủ ẩn danh; không tự chia sẻ raw ra ngoài |
| Coding agent | Không bịa số liệu; không commit định danh; báo cáo nếu phát hiện PII trong diff |

## 8. Liên quan file repo

- `.gitignore`: chặn raw, sim CSV và định dạng dữ liệu thường gặp.
- `.ai/state.yaml`: trạng thái khóa biến số / SIM / thật (ADR-028/029).
- `docs/ethics/`: PDF phê duyệt của đề tài (khi có).
- Mẫu trình bày: tuân thủ quy định phụ lục danh sách BN của đơn vị.
