# Dữ liệu nghiên cứu

Tuân thủ `docs/quality/quy-tac-an-toan-nghien-cuu.md` và ADR-005.

## Cấu trúc dự kiến

| Đường dẫn | Mục đích | Git |
| --- | --- | --- |
| `raw/` | Dữ liệu gốc bất biến | **Không** commit nội dung |
| `sensitive/` | Định danh / mapping hồ sơ | **Không** commit |
| `interim/` | Bản trung gian đang làm sạch | **Không** commit mặc định |
| `processed/` | Dataset phân tích đã ẩn danh | Chỉ khi task cho phép |
| `dictionaries/` | Data dictionary / codebook (không có dòng BN) | Được phép |

Lô `DOT-2026-08-13` đã tiếp nhận (raw gitignore). Freeze: `docs/protocol/data-freeze-record.md`. Không commit PHI.

## Tiếp nhận và QC (P5-T1)

Hướng dẫn vận hành: `docs/protocol/huong-dan-tiep-nhan-va-qc-du-lieu.md`

- Mỗi đợt nhận: điền phiếu đợt nhận (không PHI trong Git).
- QC log thiếu/ngoại lệ: lưu ngoài Git hoặc trong `interim/` (đã ignore).
- Mapping `id_bn` ↔ hồ sơ gốc: `sensitive/` / ổ nội bộ — không commit.
- Làm sạch chi tiết + changelog: task `P5-T2`.
