# Skill: medical-results-tables-expert

Use when designing, generating, checking, or commenting medical research result tables.

## When to use

- Sinh hoặc sửa bảng kết quả, `results.json`, token `{{TABLE:}}` / `{{VALUE:}}`.
- Chọn TB ± ĐLC hay trung vị; ghi mẫu số; gắn chú thích SIM/REAL.
- Rà bảng trước khi viết nhận xét chương Kết quả hoặc đóng gói DOCX.

Không dùng skill này để viết chương, rà văn phong toàn luận văn, hay dàn trang. Việc đó thuộc `phase-D`, `van-phong-hoc-thuat`, `medical-thesis-review`, `bo-cuc-luan-van`.

## PLAN-FIRST (bắt buộc)

Trước mọi sửa bảng hoặc script: mục tiêu, phạm vi, khóa dữ liệu, cổng thống kê của đề tài, cách kiểm tra.

## Nguồn sự thật

1. `.ai/state.yaml` — phase, khóa, `data_version`.
2. Dictionary đã khóa.
3. CSV đã khóa. Không sửa dữ liệu gốc.
4. Protocol / kế hoạch thống kê.
5. Bundle `analysis/outputs/<data_version>/`.

Không bịa số. Không copy số tay vào chương khi đã có token (ADR-030).

## Hai lớp năng lực

### A. Năng lực skill — thiết kế khác, không tự áp dụng

Khi thiết kế và kế hoạch thống kê **của đề tài đó** cho phép, skill biết chọn:

| Nhu cầu | Khi phù hợp | Không dùng khi |
| --- | --- | --- |
| Đếm, n, % | Định tính, nhị phân | Không nêu mẫu số |
| TB ± ĐLC | Định lượng gần đối xứng | Phân bố lệch hoặc hai cụm |
| Trung vị (khoảng tứ phân vị) | Định lượng lệch | n nhỏ mà không ghi chú |
| KTC 95% một tỷ lệ / một trung vị / một trung bình | Ước lượng một nhóm | Dùng KTC để so sánh tầng |
| χ² / Fisher | Hai nhóm, định tính | Một nhóm mô tả |
| t / Mann–Whitney / Wilcoxon | So sánh định lượng theo thiết kế | Một nhóm mô tả |
| Hồi quy | Có biến phụ thuộc và hiệp biến định trước | Một nhóm, n nhỏ, không mục tiêu |
| Kaplan–Meier | Thời gian đến biến cố có kiểm duyệt | Thay đếm tích lũy khi chưa chốt phương pháp sống còn |

Ví dụ các phép này chỉ nằm trong `references/fixture-minh-hoa-thiet-ke-khac.md`. Không ghi vào bundle đề tài khi cổng đề tài chưa mở.

### B. Cổng đề tài — đọc trước khi làm

Đọc protocol, dictionary `thong_ke_da_xac_nhan`, và xác nhận chủ nhiệm mới nhất trong `.ai/decisions.md`.

Trên đề tài tamsulosin hiện tại (một nhóm, mô tả):

- Được: số lượng, tỷ lệ, TB ± ĐLC hoặc trung vị theo biểu đồ; KTC 95% một tỷ lệ (Wilson) hoặc một trung vị (khoảng nhị thức theo thống kê thứ tự); không dùng KTC để so sánh tầng.
- Cấm: kiểm định so sánh, p-value, hồi quy, Kaplan–Meier, KTC so sánh tầng.
- Bảng cắt tầng giữ như đếm mô tả, mẫu số tầng rõ, chú thích không so sánh.
- Nhóm tuổi 19–40 / 41–60 / ≥ 61 và ngưỡng cỡ dưới 5 mm chỉ là cách trình bày, không phải biến khóa mới.
- Không mở Phase A để sửa kế hoạch thống kê.

Nếu protocol đề tài khác, làm theo protocol đó. Không mang cổng tamsulosin sang đề tài khác, và không mang kiểm định của đề tài khác vào tamsulosin.

## Cây quyết định ngắn

1. Loại biến: định tính → n, n/N, %. Định lượng → xem phân bố.
2. Mẫu số: toàn mẫu hoặc n tầng. Không dùng N toàn mẫu khi đang nói trong tầng.
3. Thiếu số: ghi n thực, không bịa.
4. Định lượng: lưu hình phân phối; lệch / hai cụm / n ≤ 8 → trung vị; không thì TB ± ĐLC.
5. Làm tròn một chữ số thập phân, nửa lên. Dấu phẩy.
6. KTC chỉ khi cổng đề tài cho phép, và chỉ cho một tỷ lệ hoặc một trung vị, không so sánh tầng.
7. Kiểm định / hồi quy / KM chỉ khi cổng đề tài mở.

Chi tiết: `references/cay-quyet-dinh-thong-ke.md`. Quy chuẩn bảng: `references/quy-chuan-bang.md`.

## Quy trình trên repo này

```text
CSV khóa + dictionary → analysis/scripts/analyze_sim_tamsulosin.py
  → analysis/outputs/<data_version>/results.json + bang-*.md + hinh-*.png + hinh-phan-bo-*.png
→ token trong nhận xét / chương Kết quả
→ scripts/inject_results.py → Pandoc → scripts/format_docx.py
```

Kiểm tra: `scripts/check_results_tables.py`, `scripts/check_state.py`, `scripts/stamp_provenance.py --check`. Không thay `check_state.py`.

Caption bảng là đoạn `Bảng 3.x. …`, không phải heading `#`.

## Cấm

- Sửa CSV / dictionary / mở khóa trong task bảng.
- Viết p-value khi cổng cấm.
- Trình bày số SIM như kết quả thật.
- Tạo kho kết quả thứ hai ngoài `analysis/outputs/<data_version>/`.
- Chạy `analyze_sim_template.py` (mẫu hai nhóm + Fisher) trên đề tài một nhóm.

## Kiểm tra sau sửa

- Checksum CSV và dictionary khớp khóa.
- `python3 analysis/scripts/analyze_sim_tamsulosin.py`
- `python3 scripts/check_results_tables.py`
- `python3 scripts/inject_results.py <file-token> --dry-run`
- `python3 scripts/check_state.py`
- `python3 scripts/stamp_provenance.py --check`
