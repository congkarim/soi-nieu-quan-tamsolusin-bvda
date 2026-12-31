<!-- provenance: phase=C profile=SIM data_version=sim-v1.0 locked=true synced=2026-12-31 -->
# Pipeline làm việc

Ngày chốt khung: `2026-08-04` (ADR-006). Cập nhật vận hành OS v2: `2026-12-31`.  
Bố cục bản in: Phase E (SIM) / Phase F (REAL).

## Nguyên tắc

1. **Một nguồn nội dung**: viết và sửa trong Markdown (UTF-8).
2. **Tham chiếu**: BibTeX / CSL — Phase B; không thêm nguồn chưa xác minh.
3. **Kết quả thống kê**: script **Python** → `analysis/outputs/<data_version>/results.json` + bảng Markdown → inject token `{{TABLE:}}` / `{{VALUE:}}` lúc build (ADR-030). Không sửa số tay lệch bundle.
4. **Không** duy trì bản thảo DOCX độc lập song song làm nguồn sự thật.
5. Luận văn và bài báo dùng **cùng nguồn kết quả**; kiểm tra chéo trước đóng gói SIM (Phase E).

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
        ├──► Luận văn DOCX (nộp / chỉnh style Phase E)
        │         │
        │         └── LibreOffice (soffice) → PDF (khi cần in)
        │
        └──► Bài báo DOCX (theo thể lệ tạp chí đã chốt)
```

## Công cụ đã xác nhận trên máy phát triển hiện tại

| Công cụ | Vai trò | Trạng thái |
| --- | --- | --- |
| Pandoc | Markdown → DOCX | Có trên máy lúc chốt ADR-006 |
| LibreOffice (`soffice`) | DOCX → PDF | Có |
| Python 3 | Phân tích thống kê | Có; ADR-007 |
| pandas / numpy | Xử lý dữ liệu | Cài khi thiết lập môi trường phân tích nếu thiếu |
| scipy / statsmodels / matplotlib | Thống kê / hình | Cài khi vào Phase C nếu thiếu |
| SPSS | — | **Không dùng** |

## Luận văn

- Nguồn: `manuscript/` (đã có stub trên template; viết nội dung ở Phase D).
- Xuất: DOCX theo hình thức đã chốt (mặc định thích ứng BSNT — ADR-003; bố cục đề tài cơ sở — ADR-032).
- Style: `templates/format-luan-van.yaml` + `templates/reference-luan-van.docx` (hệ `LV_*`) + `scripts/format_docx.py`.
- Logo: đặt file cơ quan của **đề tài mới** trong `templates/branding/` (xem `templates/branding/README.md`). Template không khóa logo một bệnh viện.
- Đề cương: viết tại `docs/protocol/` theo cổng Phase A; không dùng mẫu đề cương của đề tài cũ.

Lệnh khuyến nghị (profile SIM):

```sh
./scripts/render-luan-van.sh --sim
./scripts/render-luan-van.sh --sim --pdf
```

Hoặc thủ công:

```sh
pandoc … -o output/luan-van.docx --reference-doc=templates/reference-luan-van.docx …
python3 scripts/format_docx.py output/luan-van.docx -o output/luan-van.docx
soffice --headless --convert-to pdf --outdir output output/luan-van.docx
```

Profile REAL (Phase F, sau `LOCK-REAL`):

```sh
./scripts/render-luan-van.sh --real --pdf
```

## Bài báo

- Nguồn: Markdown riêng (`manuscript/article/`) — viết khi Phase D / khi người dùng mở gói bài báo.
- Xuất **bắt buộc DOCX** theo thể lệ tạp chí đã cung cấp (R16).
- Không nộp PDF thay cho bản thảo tạp chí trừ khi tạp chí yêu cầu thêm.

```sh
pandoc manuscript/article/ban-thao.md -o output/bai-bao.docx
```

## Những việc đã chốt định dạng (ADR-010 + ADR-032)

- File `templates/format-luan-van.yaml` (lề BSNT bộ B; `cover.end_marker` = danh mục viết tắt).
- File `templates/reference-luan-van.docx` (hệ `LV_*`).
- CSL Vancouver: `references/csl/vancouver.csl`.
- Post-process: `scripts/format_docx.py` (gắn trong `scripts/build_pre_data.sh`).
- Không ghép phụ bìa / lời cảm ơn / lời cam đoan trên mặc định đề tài cơ sở.

## Việc còn lại (phase sau, trên từng đề tài)

- Dictionary + script phân tích theo biến số đã khóa (Phase C).
- Pipeline bài báo theo thể lệ tạp chí đã xác nhận.
- LaTeX chỉ khi đơn vị bắt buộc và đã có ADR mới.
