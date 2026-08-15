# Hướng dẫn nộp tài liệu tham khảo riêng

Khi bạn có PDF, bài báo, luận văn, hoặc link nguồn riêng, làm theo lộ trình dưới đây để agent **soát** (không bịa, không tự upload bản quyền lên dịch vụ ngoài).

## Bước 1 — Thả file vào inbox

Đặt file vào:

```text
references/inbox/
```

Quy ước tên file (khuyến nghị):

```text
YYYY_TacGia_TuKhoaNgan.md   hoặc   YYYY_TacGia_TuKhoaNgan.pdf
```

Ví dụ: `2022_NguyenVietHoa_kim-xuyen-qua-da.pdf`

## Bước 2 — Khai báo kèm theo (bắt buộc nếu chỉ có PDF hoặc thiếu metadata)

Với **mỗi** tài liệu, thêm hoặc cập nhật một dòng trong:

```text
references/inbox/MANIFEST.md
```

Cột tối thiểu: tiêu đề, tác giả (nếu biết), năm, ngôn ngữ (vi/en), loại (`kinh_dien` | `ky_thuat` | `chua_xac_minh`), DOI/PMID/URL (nếu có), tên file trong inbox, ghi chú.

Nếu chưa có DOI: ghi URL ổn định hoặc “chỉ có PDF local”.

## Bước 3 — Báo agent soát

Trong chat, viết ngắn gọn, ví dụ:

> Đã bỏ N file vào `references/inbox/` — soát và đưa vào source log / notes.

Agent sẽ:

1. Đọc `MANIFEST.md` + file trong inbox.
2. Đối chiếu tiêu chí `references/chien-luoc-tim-kiem.md` (include/exclude, năm kinh điển vs kỹ thuật ≥2020).
3. Ghi vào source log (P2-T2+) và `references/notes/` khi phù hợp.
4. Chỉ thêm `references/library.bib` khi metadata đã xác minh.
5. Cập nhật đếm tỷ lệ tiếng Việt (≥ 20% danh mục cuối).

## Lưu ý Git / bản quyền

- `*.pdf` đang bị `.gitignore` (trừ một số path `templates/`, `docs/…`). PDF trong inbox **thường không vào Git** — vẫn nằm trên máy để agent đọc local.
- Không commit dữ liệu định danh người bệnh.
- Không yêu cầu agent tự tải hàng loạt fulltext có bản quyền lên cloud.

## Sau khi đã soát xong

- Bản đã chọn có thể copy (tùy bạn) sang `references/library/` để lưu fulltext làm việc.
- Metadata chính thức nằm ở `library.bib` + source log — đó mới là nguồn sự thật tham chiếu.
