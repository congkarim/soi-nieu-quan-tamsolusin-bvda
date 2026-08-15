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

## 2. Phân loại dữ liệu

| Loại | Ví dụ | Được phép trong Git? |
| --- | --- | --- |
| Raw / có định danh | Export HIS, Excel có họ tên/ngày sinh đầy đủ/SĐT/địa chỉ/số hồ sơ gốc, ảnh có khuôn mặt, DICOM | **Không** (`data/raw/`, `data/sensitive/`) |
| Interim đang làm sạch | Bản trung gian còn mã định danh nội bộ dễ truy vết ra cá nhân | **Không** (mặc định ignore) |
| Processed đã ẩn danh | Dataset phân tích chỉ còn mã nghiên cứu | Chỉ khi task cho phép và đã kiểm tra |
| Dictionary / codebook | Tên biến, mã hóa, không có dòng bệnh nhân | Có |
| Kết quả tổng hợp | Bảng n, %, không ô có n quá nhỏ dễ nhận dạng | Có khi đã QC |
| Phụ lục danh sách BN | Không họ tên đầy đủ; mã hồ sơ; có xác nhận cơ sở | Chỉ bản đã ẩn danh |

## 3. Quy tắc ẩn danh tối thiểu

Loại hoặc mã hóa: họ tên; ngày sinh đầy đủ; địa chỉ chi tiết, SĐT, CCCD; số hồ sơ gốc → mã nghiên cứu; ảnh nhận dạng / DICOM.

File mapping mã nghiên cứu ↔ mã hồ sơ gốc: lưu ngoài Git.

## 4. Lưu trữ và sao lưu

- Raw: chỉ trên môi trường được cơ quan/chủ nhiệm cho phép.
- Sao lưu raw không đẩy lên Git remote công khai.

## 5. Checklist trước mỗi commit liên quan dữ liệu / phụ lục

- [ ] Không có họ tên, SĐT, địa chỉ, ngày sinh đầy đủ của BN trong diff.
- [ ] Không stage `data/raw/`, `data/sensitive/`, file dữ liệu chưa được duyệt.
- [ ] Không dùng `git add .`.
- [ ] Phụ lục danh sách BN (nếu có) đã bỏ họ tên đầy đủ.
- [ ] Không có ảnh khuôn mặt / DICOM trong commit.

## 6. Vai trò

| Vai trò | Trách nhiệm an toàn dữ liệu |
| --- | --- |
| Chủ nhiệm đề tài | Quyết định cho phép dùng/chia sẻ dữ liệu; xác nhận bản ẩn danh |
| Thành viên nhóm | Tuân thủ ẩn danh; không tự chia sẻ raw ra ngoài |
| Coding agent | Không bịa số liệu; không commit định danh; báo cáo nếu phát hiện PII trong diff |

## 7. Liên quan file repo

- `.gitignore`: chặn raw và định dạng dữ liệu thường gặp.
- `docs/ethics/`: PDF phê duyệt của đề tài (khi có).
- Mẫu trình bày: tuân thủ quy định phụ lục danh sách BN của đơn vị.
