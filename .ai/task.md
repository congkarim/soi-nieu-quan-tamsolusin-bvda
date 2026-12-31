# Task hiện tại

## ID

`C-T1`

## Phase

C — Biến số & dữ liệu

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Mở Phase C. Lập từ điển biến từ dữ kiện protocol đã xác nhận. Khởi động dữ liệu mô phỏng để thực hành trình bày, gắn nhãn SIM rõ. Không khóa LOCK-VAR / LOCK-SIM khi người dùng chưa xác nhận.

## Kết quả

- Fetch `origin/main`: `0a17f8143b013c542360383ba19cef1cec9886d0`.
- `active_phase`: `C`. Phase C `DOING`. Phase B giữ `DONE`.
- Dictionary nháp: `data/dictionaries/bien-so-tamsulosin.yaml` và `data/dictionaries/codebook-tamsulosin.md`.
- Phiếu nháp: `data/templates/phieu-thu-thap-tamsulosin.md`.
- Script SIM: `analysis/scripts/generate_sim_tamsulosin.py`. CSV nằm `data/sim/` và không commit.
- Khóa variables / sim / real vẫn `OPEN`.
- Không viết chương. Không bịa tỷ lệ thật hay p-value.
- `check_state.py`: PASS (`active_phase='C'`). `stamp_provenance.py --check`: PASS (35 files).
- CSV SIM tái lập với seed `20261231`; cột khớp dictionary; file CSV không commit.

## Ngoài phạm vi

- Khóa LOCK-VAR / LOCK-SIM / LOCK-REAL.
- Viết chương luận văn.
- Phân tích kết quả nghiên cứu.
- Dữ liệu người bệnh thật.
- Phase D, E, F.

## Việc tiếp theo

- Người dùng xác nhận dictionary, các ô đo lường còn TODO, seed và `n_sim`.
- Chỉ khóa LOCK-VAR sau xác nhận. Sau đó mới xét LOCK-SIM.
- Không sang Phase D khi cổng C chưa đủ.
