# Task hiện tại

## ID

`B-T7`

## Phase

B — Tài liệu & trích dẫn

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Ghi việc người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30. Đóng cổng B chỉ khi các mục còn lại đủ. Không bịa nguồn. Không sang Phase C.

## Kết quả

- Fetch `origin/main`: `172b7278c0a7adb771a6cec47583ba62cab12dce`.
- Waiver: người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30 = 10%, dưới 20%. Ghi tại ADR-008 mục B-T7. Không đổi quy tắc ADR-008.
- `library.bib`: 30 entry, khóa duy nhất, đủ title/year và author hoặc editor. Không thêm nguồn.
- Evidence matrix: 30 khóa khớp bib; 29 `verified`, `sun2019tamsulosin` `verified_metadata`.
- Gap đã ghi.
- Citation: 30 khóa giải được bằng citeproc-py và `references/csl/vancouver.csl`. Manuscript chưa có `[@key]`. Khóa giả `khongcothat2026` không giải thành nguồn.
- Cổng B đóng. Phase B `DONE`, `gate_passed: "2026-12-31"`. `active_phase` vẫn `B`. Phase C vẫn `TODO`. Khóa `OPEN`.
- `check_state.py`: PASS. `stamp_provenance.py --check`: PASS (35 files).

## Ngoài phạm vi

- Bịa nguồn hoặc citation.
- Viết chương.
- Sang Phase C.
- Đổi ADR-008 thành quy tắc chung mới.

## Việc tiếp theo

- Phase C chỉ khi người dùng yêu cầu. Không tự mở.
