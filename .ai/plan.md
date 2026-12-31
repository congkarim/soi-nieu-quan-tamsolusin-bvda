# Plan — B-T7

## Mục tiêu

Ghi waiver người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30. Đóng cổng B chỉ khi bib 30 entry, matrix, gap và citation giải được. Không sang Phase C.

## Phạm vi

Ghi waiver; đối chiếu cổng; cập nhật state và file quản lý `.ai/` cùng gap/source-log. Không thêm nguồn. Không đổi `library.bib`.

## Ngoài phạm vi

Bịa nguồn; viết chương; sang Phase C; sửa ADR-008 thành quy tắc chung mới.

## Dữ kiện khóa

PICO; danh mục 30; tiếng Việt 3/30; khóa dữ liệu `OPEN`.

## Phương án đã làm

Ghi chấp nhận của người dùng. Bib 30 khóa khớp matrix. 30 khóa giải được bằng citeproc. Manuscript chưa có `[@key]`. Cổng B đóng. `active_phase` giữ `B`. C vẫn `TODO`.

## Agent

B1, B2, B3.

## Kiểm tra

`check_state.py` PASS. `stamp_provenance.py --check` PASS (35 files). Citeproc: 30/30 khóa.
