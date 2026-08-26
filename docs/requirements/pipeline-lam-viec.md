<!-- provenance: phase=OS profile=SIM data_version=none locked=false synced=2026-08-26 -->
# Pipeline làm việc sơ bộ

Ngày chốt: `2026-08-04` (ADR-006).  
Không thay thế mẫu chi tiết Phase 9.

## Nguyên tắc

1. **Một nguồn nội dung**: viết và sửa trong Markdown (UTF-8).
2. **Tham chiếu** (sau này): BibTeX / CSL — `CHƯA XÁC MINH` tool cụ thể đến Phase 2+.
3. **Kết quả thống kê**: script **Python** → `analysis/outputs/<data_version>/results.json` + bảng Markdown → inject token `{{TABLE:}}` / `{{VALUE:}}` lúc build (ADR-030). Không sửa số tay lệch bundle.
4. **Không** duy trì bản thảo DOCX độc lập song song làm nguồn sự thật.
5. Luận văn và bài báo dùng **cùng nguồn kết quả**; kiểm tra chéo ở Phase 8.

## Luồng tổng quan

```text
Ý tưởng / đề cương / chương (Markdown)
        +
Python analysis scripts → bảng/hình
        +
references (BibTeX khi có)
        │
        ▼
   Pandoc → DOCX
        │
        ├──► Luận văn DOCX (nộp / chỉnh style Phase 9)
        │         │
        │         └── LibreOffice (soffice) → PDF (khi cần in)
        │
        └──► Bài báo DOCX (Tạp chí Nghiên cứu Y học)
```

## Công cụ đã xác nhận trên máy phát triển hiện tại

| Công cụ | Vai trò | Trạng thái |
| --- | --- | --- |
| Pandoc | Markdown → DOCX | Có (`pandoc 3.8.3`) |
| LibreOffice (`soffice`) | DOCX → PDF | Có |
| Python 3 | Phân tích thống kê | Có (`3.12.3`); ADR-007 |
| pandas / numpy | Xử lý dữ liệu | Có trên máy hiện tại |
| scipy / statsmodels / matplotlib | Thống kê / hình | **Chưa đủ** — cài khi thiết lập môi trường phân tích |
| SPSS | — | **Không dùng** |

## Luận văn

- Nguồn: `manuscript/` (sẽ tạo ở P0-T5 / Phase 7).
- Xuất: DOCX theo hình thức BSNT thích ứng (ADR-003).
- Style chi tiết đã chốt ADR-010: `templates/format-luan-van.yaml` + `templates/reference-luan-van.docx` (hệ `LV_*`) + `scripts/format_docx.py` (khung bìa, số trang, map style).
- Logo: `templates/branding/logo-bvdk-dong-anh.jpg`.
- Phân tích mẫu đề cương (tham chiếu cấu trúc): `docs/requirements/phan-tich-mau-de-cuong-tvb-01.md`.

Lệnh khuyến nghị (PRE_DATA):

```sh
./scripts/build_pre_data.sh
MAKE_PDF=1 ./scripts/build_pre_data.sh
```

Hoặc thủ công:

```sh
pandoc … -o output/luan-van.docx --reference-doc=templates/reference-luan-van.docx …
python3 scripts/format_docx.py output/luan-van.docx -o output/luan-van.docx
soffice --headless --convert-to pdf --outdir output output/luan-van.docx
```

## Bài báo (Tạp chí Nghiên cứu Y học)

- Nguồn: Markdown riêng (ví dụ `manuscript/article/`) — tạo khi bắt đầu P7-T5.
- Xuất **bắt buộc DOCX** theo thể lệ tạp chí (Arial/Times ≥12, A4, ≤4000 từ, trích dẫn AMA, file thông tin tác giả tách riêng).
- Không nộp PDF thay cho bản thảo tạp chí trừ khi tạp chí yêu cầu thêm.

```sh
pandoc manuscript/article/main.md -o output/bai-bao.docx
```

## Những việc đã chốt định dạng (ADR-010)

- File `templates/format-luan-van.yaml` (lề BSNT bộ B).
- File `templates/reference-luan-van.docx` (Times 13, `LV_*`).
- CSL Vancouver: `references/csl/vancouver.csl`.
- Post-process: `scripts/format_docx.py` (gắn trong `scripts/build_pre_data.sh`).

## Việc còn lại (phase sau)

- Script CI xuất bản tự động (nếu cần).
- Pipeline bài báo NCYH riêng (CSL AMA / thể lệ tạp chí).
- LaTeX (nếu sau này bắt buộc).

## Smoke test P0-T4

Xem kết quả trong `.ai/plan.md` (chạy trên máy phát triển ngày chốt).
