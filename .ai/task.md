# Task hiện tại

## ID

`C-T2`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Ghi xác nhận người dùng vào dictionary và codebook. Khóa LOCK-VAR chỉ khi skill Phase C cho phép sau xác nhận này. Không khóa SIM.

## Kết quả

- Fetch `origin/main`: `fcf829520adfbd4ad0e53daac9f2a2a6e8a43097`.
- Xác nhận: giới `nam`/`nu`; tuổi năm tròn; cỡ sỏi mm trên CT không cản quang; không bắt buộc CT sau 1 tháng nếu sỏi đã ra; CT kết cục là CT tiết niệu không cản quang; thời điểm sỏi ra theo ngày người bệnh báo hoặc ngày khám; không thêm biến ngoài protocol.
- Đã cập nhật dictionary, codebook và phiếu thu thập.
- `LOCK-VAR`: `LOCKED`, version `var-v1.0`, source `data/dictionaries/bien-so-tamsulosin.yaml`, sha256 `a4197cabeb95e60636034d1c45cd31cdf5f08a6b8fa4558d1bd828da87bce230`.
- `LOCK-SIM` và `LOCK-REAL` vẫn `OPEN`.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS (35 files).
- Không bịa dữ liệu thật. Không viết chương.

## Ngoài phạm vi

- Khóa LOCK-SIM / LOCK-REAL.
- Phân tích kết quả.
- Dữ liệu người bệnh thật.
- Viết chương.
- Phase D, E, F.

## Việc tiếp theo

- Xác nhận seed và `n_sim` rồi mới xét LOCK-SIM.
- Không sang Phase D khi cổng C chưa đủ.
