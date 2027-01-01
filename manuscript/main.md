<!-- provenance: phase=C profile=SIM data_version=sim-v1.4 locked=true synced=2027-01-01 -->
# Thứ tự ghép (tham chiếu)

1. `front-matter/bia.md`
2. `front-matter/danh-muc-viet-tat.md`
3. Mục lục (Pandoc `-s --toc` sinh trong build; gắn thêm TLTK + Phụ lục)
4. `front-matter/danh-muc-bang.md`
5. `front-matter/danh-muc-hinh.md`
6. `front-matter/danh-muc-bieu-do.md` (khung bảng 2 cột luôn có trong manuscript; chỉ omit khi in nếu chưa có dòng «Biểu đồ n.»)
7. `chapters/01-mo-dau.md` … `06-ket-luan-kien-nghi.md` (Kết luận và Khuyến nghị tách heading)
8. Tài liệu tham khảo (citeproc)
9. Phụ lục `I`–`IV` (số La Mã; không danh sách BN; không phụ lục đạo đức mặc định)

Không ghép: phụ bìa, lời cảm ơn, lời cam đoan (đề tài cơ sở — ADR-032).

Script: `scripts/build_pre_data.sh`. Tóm tắt VI/EN: chỉ dùng cho `article/`.
