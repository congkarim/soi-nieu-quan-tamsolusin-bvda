<!-- provenance: phase=C profile=SIM data_version=sim-v1.1 locked=true synced=2026-12-31 -->
# Báo cáo kiểm tra định dạng luận văn (PRE_DATA) — sau sửa nhận xét

Ngày: `2026-08-05` (tối).  
Căn cứ: nhận xét duyệt PDF + `docs/quality/ke-hoach-sua-sau-ra-soat-pre-data.md` + ADR-010 bổ sung.

## Đã triển khai

| Yêu cầu | Trạng thái |
| --- | --- |
| Số trang giữa–dưới (footer) | Có (section thân) |
| Font 14 thống nhất | Có (`format-luan-van.yaml` + reference) |
| Đánh số 1 từ Đặt vấn đề → hết kết luận; không số TLTK/phụ lục | 4 section: cover / front / body / back |
| Ngắt trang đầu khối lớn | `pageBreakBefore` trên heading lớn |
| Bìa: bỏ “Bìa luận văn”; Sở Y tế không đậm; logo dưới tên BV; ĐỀ TÀI CƠ SỞ; bỏ chuyên ngành/loại CT; thành viên; bỏ kẻ ngang; khung | Có |
| Bỏ phụ bìa | Có |
| Tóm tắt không vào LV | Có (giữ file cho bài báo) |
| Mục lục Pandoc tự sinh | Có (`-s --toc`) |
| Trang chờ danh mục VT/bảng/hình/biểu đồ | Có |
| CHƯƠNG viết hoa | Có |
| Bỏ viết tắt BN/BC | Có (viết đủ) |
| Tổng quan: lịch sử điều trị; trong nước/thế giới; không bảng; 5 hình + nguồn | Có |
| Sơ đồ chọn mẫu → Ch.2 (Hình 2.1) | Có |
| Bảng biến 2.6 + Phụ lục IV | Có |
| Bảng KQ nhóm hàng | Có |

## Lệnh

```bash
REBUILD_REFERENCE=1 MAKE_PDF=1 ./scripts/build_pre_data.sh
```

## Việc người dùng còn rà / bổ sung

- [ ] In thử: khung bìa có đều mép không
- [ ] Field số trang hiện đúng trong Word/LibreOffice
- [ ] Ảnh trong mổ / sau mổ (tự cập nhật sau)
- [ ] Mục lục: số trang cụ thể (bản Markdown TOC chưa có số trang in — có thể cập nhật tay hoặc TOC field Word sau)
- [ ] Không còn trang trắng thừa do page break chồng

## Kết luận

Bản PRE_DATA đã được rebuild theo nhận xét chính. **Người dùng xác nhận duyệt** (`2026-08-05`). Task `P8-T11` đóng; chuyển `P8-T12`.

Ảnh trong mổ/sau mổ và tinh chỉnh nhỏ (nếu còn) có thể bổ sung sau, không chặn đóng WP5.
