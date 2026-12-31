# Task hiện tại

## ID

`B-T4`

## Phase

B — Tài liệu & trích dẫn

## Trạng thái

`DONE` / `HANDOFF`

## Mục tiêu

Ghi quyết định bỏ qua bài tiếng Việt khi toàn văn không lấy được. Chỉ dùng nguồn đã xác minh. Hoàn tất matrix và gap nếu còn mở. Kiểm tra cổng B. Không bịa citation. Không viết chương. Không sang Phase C.

## Kết quả

- `origin/main` lúc bắt đầu: `4910a1bc190e12e3284cb1bb88fa97ab2464a45a`.
- `active_phase` giữ `B`. `phases.B.status=DOING`. Cổng B chưa đạt.
- Đã ghi quyết định skip vào source-log và gap.
- Gỡ 3 entry bib tiếng Việt chưa có toàn văn. Bib còn 80. Tiếng Việt xác minh 2/80 = 2,5%.
- ADR-008 cần ≥ 20%. Không đủ nếu không dùng bài chưa xác minh. Cổng B để mở.
- Không viết chương. Không sang Phase C. Khóa vẫn `OPEN`.

## Ngoài phạm vi

- Viết chương luận văn.
- Đóng cổng Phase B khi tiêu chí chưa đủ.
- Trích toàn văn tiếng Việt chưa lấy được.
- Phase C/D/E/F.
- Bịa DOI/PMID/tác giả/số liệu.

## Việc tiếp theo

- Cổng B chỉ xét khi tỷ lệ tiếng Việt đạt bằng nguồn đã xác minh, hoặc khi ADR-008 được đổi.
- Không sang Phase C khi cổng B còn mở.
