# Roadmap

## Mục tiêu tổng thể

Xây dựng và hoàn thiện đề tài cơ sở theo AI Project OS **v2.0.0** (mô hình phase A–F), xuất PDF/DOCX sẵn sàng in.

Chi tiết ánh xạ và định tuyến: `docs/requirements/ban-do-phase-a-f.md` (ADR-026).

## Chú giải trạng thái

- Task: `TODO` / `PLANNING` / `DOING` / `VERIFYING` / `DONE` / `HANDOFF` / `BLOCKED` / `WAITING`
- Khóa dữ liệu: `OPEN` / `LOCKED` / `STALE` (xem `.ai/state.yaml`, ADR-029)

### Profile xuất bản (ADR-009 + ADR-030)

- **SIM** (alias `PRE_DATA`): bản in dùng `LOCK-SIM`; số liệu từ bundle sim.
- **REAL** (alias `FINAL_REAL_DATA`): bản nộp dùng `LOCK-REAL`; chỉ sau Phase F.

## Trạng thái hiện tại

- OS: **v2.0.0** — đề tài mới đã clone; bootstrap Phase A.
- `active_phase` trong `.ai/state.yaml`: **A**.
- Phase A: `DOING` (A-T48; đã sửa đặt vấn đề; chưa đóng Phase A). Mốc cũ: Phase A từng `DONE` tại A-T6, cổng `2026-12-31`. Phase B: `DONE` (B-T7; mốc cũ, chưa mở lại, chưa sửa `library.bib`). Phase C: `DOING` nhưng tạm dừng (C-T20; SIM `sim-v1.6`; chưa sửa dictionary). Phase D–F: `TODO`.
- Khóa variables: `STALE` (`var-v1.5`). Khóa sim: `STALE` (`sim-v1.6`). Khóa real: `OPEN`. Đánh `STALE` vì protocol vòng mới đổi nội dung Phase A; dictionary và SIM cũ không còn khớp. Không tự mở khóa.

## Bảng các phase

| Phase | Tên | Trạng thái |
| --- | --- | --- |
| A | Vấn đề & đề cương | `DOING` |
| B | Tài liệu & trích dẫn | `DONE` |
| C | Biến số & dữ liệu | `DOING` |
| D | Viết chương (.md) | `TODO` |
| E | Đóng gói bản SIM | `TODO` |
| F | Dữ liệu thật | `TODO` (chỉ khi có data thật) |

## Task khởi tạo template (OS)

| ID | Task | Trạng thái |
| --- | --- | --- |
| OS-T1 | Back-port khung + ADR-026…031 + state/agents/skills | `DONE` / `HANDOFF` |
| OS-T2 | Smoke test build SIM stub | `DONE` |
| OS-T3 | Chốt ADR-032 + đồng bộ onboarding OS v2 trước clone đề tài mới | `DONE` / `HANDOFF` |

## Task Phase A

| ID | Task | Trạng thái |
| --- | --- | --- |
| A-T1 | Bootstrap đề tài: clone, điền thông tin đã xác nhận, smoke SIM stub | `DONE` / `HANDOFF` |
| A-T2 | Điền các ô thông tin người dùng đã xác nhận; ô chưa trả lời giữ TODO | `DONE` / `HANDOFF` |
| A-T3 | Soạn vấn đề nghiên cứu và PICO; chốt mục tiêu cụ thể và tiêu chuẩn chọn/loại | `DONE` / `HANDOFF` |
| A-T4 | Soạn thiết kế nghiên cứu; chốt kế hoạch thống kê mô tả; ô chưa chốt giữ TODO | `DONE` / `HANDOFF` |
| A-T5 | Soạn dàn ý đề cương chi tiết; chốt dàn ý; ô để trống có chủ đích giữ nguyên | `DONE` / `HANDOFF` |
| A-T6 | Ghi nhận không có mẫu đơn vị và chốt tên thiết kế | `DONE` / `HANDOFF` |
| A-T7 | Mở lại Phase A; so sánh chủ đề khả thi; chưa chốt chủ đề | `DONE` / `HANDOFF` |
| A-T8 | Ghi chủ đề đã chọn; lập phương án kết cục; chưa chốt tên | `DONE` / `HANDOFF` |
| A-T9 | Ghi thiết kế kết hợp và kết cục chính KC-1; còn điểm mở | `DONE` / `HANDOFF` |
| A-T10 | Ghi đủ kết cục để đề xuất tên; chưa chốt tên | `DONE` / `HANDOFF` |
| A-T11 | Ghi tên và phạm vi đã chốt; tìm tài liệu vòng mới; chưa xây biến số | `DONE` / `HANDOFF` |
| A-T12 | Nhận 15 nguồn; lập kế hoạch biến số, phân tích và trình bày; chưa sửa dictionary | `DONE` / `HANDOFF` |
| A-T13 | Ghi lời chủ nhiệm về đo lường; giữ TODO phần chưa nói; ba điểm lệch còn mở | `DONE` / `HANDOFF` |
| A-T14 | Ghi lời chủ nhiệm về các câu còn mở; đề xuất creatinin chưa khóa; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T15 | Ghi chấp nhận creatinin KDIGO và quy tắc CT khác nhau của hai nhánh; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T16 | Ghi loại cả hai nhánh khi không có CT; đề xuất NKTN, thang thận giãn và cách ghi creatinin; chưa khóa đề xuất | `DONE` / `HANDOFF` |
| A-T17 | Ghi chấp nhận NKTN, thang SFU và cách ghi creatinin; cách đọc độ SFU trên CT còn mở | `DONE` / `HANDOFF` |
| A-T18 | Ghi lời yêu cầu đề xuất cách đọc độ SFU; đề xuất chưa khóa | `DONE` / `HANDOFF` |
| A-T19 | Ghi chấp nhận cách đọc độ thận giãn; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T20 | Ghi mốc 1 tháng, CT không cản quang và loại sỏi hai bên; điểm lệch 4 tuần với 1 tháng còn mở | `DONE` / `HANDOFF` |
| A-T21 | Ghi tuyển chọn khi không muốn mổ và mốc 30 viên; phần còn khác chữ với 1 tháng còn mở | `DONE` / `HANDOFF` |
| A-T22 | Ghi chỉ định chưa làm thủ thuật không tính là đã can thiệp; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T23 | Ghi chủ nhiệm trả lời Đúng: hết sỏi xác nhận bằng CT sau 30 viên; chữ 1 tháng là cách gọi mốc đó | `DONE` / `HANDOFF` |
| A-T24 | Ghi hồi cứu chỉ nhận người dùng đúng phác đồ tamsulosin 0,4 mg; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T25 | Ghi tuổi >= 18 và sỏi dưới 10 mm; đề xuất danh mục can thiệp chưa khóa | `DONE` / `HANDOFF` |
| A-T26 | Ghi danh mục chủ nhiệm đưa ra; stent JJ và kết cục còn mở | `DONE` / `HANDOFF` |
| A-T27 | Ghi “Có tính”: đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp | `DONE` / `HANDOFF` |
| A-T28 | Ghi tuổi tính trên EMR và sỏi > 10 cũng loại; lúc đó sỏi đúng 10 mm còn mở | `DONE` / `HANDOFF` |
| A-T29 | Ghi “Nhận”: sỏi đúng 10 mm thì nhận; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T30 | Ghi “Lấy tại thời điểm khám dùng thuốc”: tuổi trên EMR lấy tại mốc đó; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T31 | Ghi các mục đo lường còn lại; ba mục đang chờ làm rõ; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T32 | Ghi ba đề xuất đã chọn: chọn phim, thời gian đến CT, biến cố không dẫn đến dừng; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T33 | Sửa mục đang chờ làm rõ: điểm 4, 6 và 8 đã chốt bằng ba đề xuất; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T34 | Ghi chín câu trả lời; hai mục còn mở; ba đề xuất chưa khóa; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T35 | Ghi ba đề xuất đã chọn: mã nghiên cứu, một lý do chính, đau không kiểm soát; hai mục còn mở; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T36 | Ghi hai mục chủ nhiệm làm rõ: “Can thiệp khác” và giới trên hồ sơ; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T37 | Sửa câu cũ còn nói chủ nhiệm chưa nói khi lời sau đã chốt; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T38 | Ghi bốn câu chủ nhiệm trả lời; mất theo dõi còn mở; đề xuất kiểm định chưa khóa; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T39 | Ghi người hồi cứu đã có CT mà mất theo dõi vẫn vào mẫu phân tích kết cục; tiến cứu chưa nói; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T40 | Ghi hai mục chủ nhiệm chọn: kiểm định Chi-square và Fisher exact; mất theo dõi tiến cứu giống hồi cứu; bước biến chưa đóng | `DONE` / `HANDOFF` |
| A-T41 | Ghi chủ nhiệm duyệt bộ biến và mười tiêu đề bảng; bước biến vòng làm lại đã duyệt; chưa lập dàn ý; chưa đóng Phase A | `DONE` / `HANDOFF` |
| A-T42 | Cập nhật protocol vòng mới; đánh STALE khóa cũ; chưa lập dàn ý; chưa đóng Phase A | `DONE` / `HANDOFF` |
| A-T43 | Ghi hai mục tiêu nguyên văn, viết lại đặt vấn đề, ghi mốc chọn phim khi dừng sớm và quy tắc lấy sỏi trước CT; chưa lập dàn ý | `DONE` / `HANDOFF` |
| A-T44 | Gỡ câu vận hành khỏi mục tiêu trên đề cương và p1; giữ nguyên văn hai mục tiêu | `DONE` / `HANDOFF` |
| A-T45 | Ghi ngày kết thúc tiến cứu, CT đầu vào, loại khi tự dùng quá 30 viên, tuyển liên tiếp, và không xếp đau không dừng điều trị vào mục tiêu | `DONE` / `HANDOFF` |
| A-T46 | Lập dàn ý đề cương chi tiết vòng mới; chưa đóng Phase A | `DONE` / `HANDOFF` |
| A-T47 | Viết lại đặt vấn đề và thêm dàn ý tổng quan tài liệu; chưa đóng Phase A | `DONE` / `HANDOFF` |
| A-T48 | Rút gọn đặt vấn đề; sửa tần suất, khoảng trống tài liệu đã tìm và câu hỏi tư vấn; chưa đóng Phase A | `DONE` / `HANDOFF` |

## Task Phase B

| ID | Task | Trạng thái |
| --- | --- | --- |
| B-T1 | Khởi động tài liệu và trích dẫn đã xác minh | `DONE` / `HANDOFF` |
| B-T2 | Sàng tiếp tài liệu đã xác minh | `DONE` / `HANDOFF` |
| B-T3 | Xác minh các bản ghi MEDLINE còn lại | `DONE` / `HANDOFF` |
| B-T4 | Bỏ qua toàn văn tiếng Việt chưa lấy được | `DONE` / `HANDOFF` |
| B-T5 | Rút gọn thư mục còn tối đa 30 nguồn | `DONE` / `HANDOFF` |
| B-T6 | Tìm lại nguồn tiếng Việt đã xác minh | `DONE` / `HANDOFF` |
| B-T7 | Đóng phase B theo chấp nhận của người dùng | `DONE` / `HANDOFF` |

## Task Phase C

| ID | Task | Trạng thái |
| --- | --- | --- |
| C-T1 | Khởi động từ điển biến và dữ liệu mô phỏng | `DONE` / `HANDOFF` |
| C-T2 | Xác nhận từ điển biến | `DONE` / `HANDOFF` |
| C-T3 | Khóa dữ liệu mô phỏng | `DONE` / `HANDOFF` |
| C-T4 | Phân tích mô tả dữ liệu mô phỏng | `DONE` / `HANDOFF` |
| C-T5 | Bổ sung bảng kết quả mô phỏng | `DONE` / `HANDOFF` |
| C-T6 | Làm lại bảng kết quả mô phỏng | `DONE` / `HANDOFF` |
| C-T7 | Nâng bảng kết quả và KTC 95% một ước lượng | `DONE` / `HANDOFF` |
| C-T8 | Bổ sung nhận xét 18 bảng và DOCX nghiệm thu | `DONE` / `HANDOFF` |
| C-T9 | Áp dụng quy tắc đo sỏi; khóa lại VAR/SIM | `DONE` / `HANDOFF` |
| C-T10 | Sinh lại SIM sim-v1.2; kế hoạch bảng/biểu đồ chưa duyệt | `DONE` / `HANDOFF` |
| C-T11 | Áp dụng danh mục đã duyệt; thêm bảng hai chiều CT; xem thử | `DONE` / `HANDOFF` |
| C-T12 | Áp dụng định nghĩa sỏi đã ra chỉ khi CT xác nhận; sinh sim-v1.3; xem thử LV | `DONE` / `HANDOFF` |
| C-T13 | Áp tiêu đề LV đã duyệt; sửa trình bày B1–B12; giữ nguyên số | `DONE` / `HANDOFF` |
| C-T14 | Áp tiêu đề rút gọn LV-1 đến LV-7 đã duyệt; giữ nguyên số | `DONE` / `HANDOFF` |
| C-T15 | Sinh lại SIM sim-v1.4; thêm bên sỏi, creatinin và số lần đặt Voltaren | `DONE` / `HANDOFF` |
| C-T16 | Làm lại bộ biến và bảng gọn; đổi thuật ngữ đào thải sỏi; khóa var-v1.4 và sim-v1.5 | `DONE` / `HANDOFF` |
| C-T17 | Chỉnh trình bày bảng LV: thêm n ở tiêu đề, bỏ cột n, nhóm hàng | `DONE` / `HANDOFF` |
| C-T18 | Rút gọn nội dung bảng LV, bỏ hàng lặp và hàng kỹ thuật | `DONE` / `HANDOFF` |
| C-T19 | Tách LV-1, thêm đoạn sỏi lúc chọn và bảng so sánh theo nhóm | `DONE` / `HANDOFF` |
| C-T20 | Bỏ LV-2 khỏi bộ gọn, chỉnh LV-5/LV-6/LV-7 theo rà soát | `DONE` / `HANDOFF` |

## Nhật ký

- `2026-08-26`: Chuyển roadmap sang mô hình A–F (ADR-026); giữ pipeline MD→DOCX→PDF.
- `2026-12-31`: OS-T3 — chốt ADR-032, đồng bộ onboarding A–F, sẵn sàng clone đề tài mới sang thư mục riêng.
- `2026-12-31`: Clone đề tài tamsulosin tại BV Đông Anh; mở A-T1 bootstrap Phase A.
- `2026-12-31`: A-T1 xong bootstrap; Phase A vẫn `DOING`; B–F `TODO`; khóa `OPEN`.
- `2026-12-31`: A-T2 điền ô đã xác nhận; tên chính thức chưa chốt; Phase A vẫn `DOING`; B–F `TODO`.
- `2026-12-31`: A-T2 ghi R10 dữ liệu mô phỏng (profile SIM, dữ liệu thật báo sau) và R12 chưa biết; Phase A vẫn `DOING`; không mở Phase F.
- `2026-12-31`: A-T2 chốt tên đề tài chính thức trùng tên tạm; Phase A vẫn `DOING`.
- `2026-12-31`: A-T3 soạn vấn đề nghiên cứu và PICO; ô chưa xác nhận giữ TODO; Phase A vẫn `DOING`; chưa sang B/C.
- `2026-12-31`: A-T3 ghi nhận vị trí sỏi cả ba vị trí, cỡ dưới 10 mm, so sánh hai nhóm, định nghĩa kết cục trên CT tiết niệu, chọn mẫu thuận tiện; tiêu chuẩn chọn/loại và mục tiêu cụ thể giữ đề xuất / TODO; không ghi số cỡ mẫu; Phase A vẫn `DOING`.
- `2026-12-31`: A-T3 đổi tên đề tài sang sỏi niệu quản đoạn xa, bỏ nhóm so sánh; cỡ sỏi giữ dưới 10 mm; mục tiêu cụ thể giữ đề xuất; khóa vẫn `OPEN`, không đánh STALE; Phase A vẫn `DOING`.
- `2026-12-31`: A-T3 chốt mục tiêu cụ thể; không đưa CT hay cỡ sỏi vào câu mục tiêu; PICO giữ CT và cỡ dưới 10 mm; Phase A vẫn `DOING`.
- `2026-12-31`: A-T3 chốt tiêu chuẩn chọn và loại; trích nhãn Anh và Hoa Kỳ đã xác minh; không tuyên bố nhãn Việt Nam; Phase A vẫn `DOING`.
- `2026-12-31`: A-T4 soạn thiết kế nghiên cứu tiến cứu một nhóm; không nhóm so sánh; chọn mẫu thuận tiện không số; CT sau 1 tháng; thống kê và cỡ mẫu giữ TODO; không bịa kiểm định hay số đạo đức; chưa tạo đề cương chi tiết; Phase A vẫn `DOING`.
- `2026-12-31`: A-T4 ghi nhận tuyển liên tiếp thay chọn mẫu thuận tiện; tuổi trên 18; giới không cố định; Harnal Ocas một viên mỗi sáng trước bữa ăn; CT phân loại đoạn gần và đoạn xa, cỡ sỏi từ CT tiết niệu không cản quang; lấy hết người đủ tiêu chuẩn, không tính cỡ mẫu; R12 giữ TODO; Phase A vẫn `DOING`.
- `2026-12-31`: A-T4 chốt kế hoạch thống kê mô tả: số lượng và tỷ lệ sỏi đã ra; sỏi chưa ra mô tả đổi đoạn và đổi cỡ; biến định lượng trung bình–ĐLC hoặc trung vị nếu lệch; không kiểm định so sánh; Phase A vẫn `DOING`.
- `2026-12-31`: A-T5 soạn dàn ý đề cương chi tiết từ dữ kiện đã xác nhận; ô chưa chốt giữ TODO; không bịa cỡ mẫu, kiểm định, citation hay số đạo đức; chưa đánh Phase A `DONE`; chưa sang B/C.
- `2026-12-31`: A-T5 ghi nơi tuyển là người bệnh đến khám, chữa bệnh tại Bệnh viện Đa khoa Đông Anh; số phê duyệt đạo đức để trống có chủ đích để điền tay sau; chưa chốt thuốc dùng kèm, sỏi ra sớm, kết cục phụ, cách xác định phân bố lệch; Phase A vẫn `DOING`.
- `2026-12-31`: A-T5 chốt thuốc dùng kèm chỉ giảm đau khi đau, không thuốc hỗ trợ tống sỏi khác; sỏi ra trước 1 tháng thì dừng tamsulosin và ghi thời điểm ra; kết cục phụ là số ngày đến khi sỏi ra; phân bố lệch dùng trung vị khi biểu đồ lệch, nếu không thì trung bình và độ lệch chuẩn; số phê duyệt vẫn để trống; Phase A vẫn `DOING`.
- `2026-12-31`: A-T5 chốt dàn ý đề cương theo yêu cầu người dùng; giữ số phê duyệt đạo đức để trống; chưa đánh Phase A `DONE` vì mẫu đơn vị và cách gọi loại thiết kế còn TODO; chưa sang B.
- `2026-12-31`: A-T6 ghi nhận đơn vị không có file mẫu trình bày, dùng dàn ý đã chốt làm khung, chốt tên thiết kế nghiên cứu tiến cứu, mô tả, một nhóm, không có nhóm so sánh; cổng Phase A đủ; Phase A `DONE`; chưa sang B.
- `2026-12-31`: B-T1 mở Phase B; đóng băng chiến lược tìm; thêm 18 entry BibTeX đã xác minh; matrix và gap khởi động; chưa đóng cổng B; chưa sang C.
- `2026-12-31`: B-T2 sàng đủ PubMed S1/S2; thêm 36 entry BibTeX đã mở MEDLINE/toàn văn; toàn văn Việt Nam pending chưa mở; chưa đóng cổng B; chưa sang C.
- `2026-12-31`: B-T3 mở MEDLINE 30 PMID pending; thêm 29 entry BibTeX; loại 1 bản ghi sau tán; tiếng Việt tạm 5/83; chưa đóng cổng B; chưa sang C.
- `2026-12-31`: B-T4 ghi quyết định bỏ qua toàn văn tiếng Việt chưa lấy được; gỡ 3 bib chưa xác minh toàn văn; tiếng Việt xác minh 2/80; cổng B để mở vì ADR-008; chưa sang C.
- `2026-12-31`: B-T5 rút thư mục còn 30 nguồn đã xác minh; giữ 2 nguồn tiếng Việt; tiếng Việt 2/30; cổng B để mở vì ADR-008; chưa sang C.
- `2026-12-31`: B-T6 tìm lại nguồn tiếng Việt; thêm `trinhtuan2020tamsulosin`; giữ 3 nguồn tiếng Việt; tiếng Việt 3/30; cổng B để mở vì ADR-008; chưa sang C.
- `2026-12-31`: B-T7 ghi waiver người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30; cổng B đóng; Phase B `DONE`; chưa sang C.
- `2026-12-31`: C-T1 mở Phase C; dictionary nháp từ protocol đã xác nhận; SIM thực hành gắn nhãn; chưa khóa LOCK-VAR / LOCK-SIM; chưa viết chương.
- `2026-12-31`: C-T2 ghi xác nhận mã hóa dictionary; không thêm biến ngoài protocol; chưa khóa LOCK-SIM; chưa viết chương.
- `2026-12-31`: C-T3 sinh CSV SIM từ LOCK-VAR; khóa LOCK-SIM `sim-v1.0` seed `20261231` n=`20`; chưa phân tích; chưa viết chương.
- `2026-12-31`: C-T4 phân tích mô tả bản SIM; bảng/hình gắn nhãn SIM; không p-value; chưa viết chương.
- `2026-12-31`: C-T5 bổ sung 17 bảng kết quả mô phỏng từ CSV đã khóa; mọi số gắn nhãn SIM; không p-value; chưa viết chương.
- `2026-12-31`: C-T6 làm lại 18 bảng kết quả mô phỏng đủ dày từ CSV đã khóa; dấu phẩy thập phân; không p-value; chưa viết chương.
- `2026-12-31`: C-T7 nâng skill và quy trình bảng; thêm KTC 95% một tỷ lệ Wilson và một trung vị; không kiểm định so sánh; chưa mở Phase D/E.
- `2026-12-31`: C-T8 bổ sung nhận xét token đủ 18 bảng; DOCX nghiệm thu đủ 18 bảng; Bảng 3.2 hiện KTC 95% trung vị; chưa mở Phase D/E.
- `2026-12-31`: C-T9 ghi quy tắc đo sỏi; mở khóa rồi khóa lại `var-v1.1` / `sim-v1.1`; dẫn xuất CSV không bịa A × B; phân tích lại trên đường kính lớn nhất; chưa mở Phase D/E.
- `2026-12-31`: C-T10 sinh lại SIM `sim-v1.2` seed `2026123110`; giữ `sim-v1.0`/`sim-v1.1`; phân tích trên đường kính lớn nhất; kế hoạch bảng/biểu đồ chưa duyệt; phase C vẫn `DOING`.
- `2026-12-31`: C-T11 áp dụng danh mục đã duyệt; thêm Bảng 3.19 chiều dài và chiều rộng CT; xuất bộ xem thử; phase C vẫn `DOING`.
- `2026-12-31`: C-T12 áp dụng định nghĩa CT xác nhận; khóa `var-v1.2` / `sim-v1.3`; xuất bộ xem thử LV-1 đến LV-7; phase C vẫn `DOING`.
- `2027-01-01`: C-T13 áp tiêu đề LV đã duyệt và sửa trình bày B1–B12; giữ nguyên số; phase C vẫn `DOING`.
- `2027-01-01`: C-T14 áp tiêu đề rút gọn LV-1 đến LV-7 đã duyệt; giữ nguyên số; không điền bên sỏi, creatinin, số lần đặt Voltaren; phase C vẫn `DOING`.
- `2027-01-01`: C-T15 sinh lại SIM `sim-v1.4`; khóa `var-v1.3` / `sim-v1.4`; thêm bên sỏi, creatinin và số lần đặt Voltaren vào bảng LV; giữ `sim-v1.3`; phase C vẫn `DOING`.
- `2027-01-01`: C-T16 triển khai kế hoạch đã duyệt: đổi "tống sỏi" sang "đào thải sỏi", đổi tên biến kỹ thuật, bỏ hàng tiêu chuẩn chọn/loại khỏi LV-3 bộ gọn, giữ bảng kiểm toán nội bộ, sinh và khóa `sim-v1.5` phụ thuộc `var-v1.4`; phase C vẫn `DOING`.
- `2027-01-01`: C-T17 chỉnh trình bày bộ bảng `sim-v1.5` theo góp ý chủ nhiệm: tiêu đề LV thêm `(n = …)`, bỏ cột `n`, nhóm hàng cùng nội dung; không đổi CSV và không đổi khóa; phase C vẫn `DOING`.
- `2027-01-01`: C-T18 rút gọn nội dung bảng `sim-v1.5`: bỏ hàng lặp và hàng kỹ thuật khỏi bảng chính, giữ các chỉ số có ý nghĩa; phần kỹ thuật chuyển vào chú thích; không đổi CSV và không đổi khóa; phase C vẫn `DOING`.
- `2027-01-01`: C-T19 mở khóa C, thêm biến đoạn sỏi lúc chọn, sinh `sim-v1.6`, khóa `var-v1.5` / `sim-v1.6`; tách LV-1 thành hai bảng, đổi tiêu đề LV-3 và thêm bảng so sánh tỷ lệ đào thải theo nhóm với giá trị p tham khảo trên dữ liệu SIM; phase C vẫn `DOING`.
- `2027-01-01`: C-T20 áp vòng rà soát trình bày trên `sim-v1.6`: bỏ LV-2 khỏi bộ gọn, chỉnh mẫu số LV-5, rút LV-6, tách creatinin khỏi LV-7 sang bảng riêng; không đổi CSV `sim-v1.6`; phase C vẫn `DOING`.
- `2027-01-01`: A-T7 chủ nhiệm đồng ý mở lại Phase A và bắt đầu bằng so sánh chủ đề khả thi tại Bệnh viện Đa khoa Đông Anh. Giữ mốc A-T6, B-T7, C-T20, khóa `var-v1.5` / `sim-v1.6`. Chưa chọn chủ đề, chưa chốt outcome, chưa chốt tên, chưa lập dàn ý. Chưa sửa biến, SIM, bảng. Chưa mở D/E/F. Chưa đánh STALE vì nội dung Phase A chưa đổi.
- `2027-01-01`: A-T8 chủ nhiệm chọn phương án 1, sỏi niệu quản và điều trị nội khoa hỗ trợ đào thải. Chưa chốt tên. Chưa chốt outcome. Chưa chọn tiến cứu hay hồi cứu. Lập phương án kết cục để chủ nhiệm chọn. Chưa sửa protocol, dictionary, SIM, bảng. Chưa đánh STALE.
- `2027-01-01`: A-T9 ghi thiết kế tiến cứu kết hợp hồi cứu; hồi cứu chỉ lấy người dùng thuốc đúng phác đồ và có CT hệ tiết niệu xác nhận hết sỏi trong 1 tháng dùng thuốc; kết cục chính KC-1. Chưa chốt tên, loại phim tiến cứu, mẫu số, kết cục phụ. Chưa sửa protocol thành bản khóa. Chưa sửa dictionary, SIM, bảng. Chưa đánh STALE.
- `2027-01-01`: A-T10 ghi tiến cứu cũng xác nhận bằng CT hệ tiết niệu trong 1 tháng; người không có phim hoặc mất theo dõi giữ trong mẫu số, ghi chưa xác nhận hết sỏi; kết cục phụ KP-1, KP-2, KP-3, KP-5; không chọn KP-4. Bước kết cục đủ để đề xuất tên. Chưa chốt tên. Chưa sửa protocol, dictionary, SIM, bảng. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T11 ghi tên chính thức và phạm vi sỏi niệu quản đoạn xa, có đánh giá tính an toàn. KP-5 giữ; ngưỡng an toàn ghi TODO. Bắt đầu tìm tài liệu vòng mới. Chưa khóa phác đồ thuốc. Chưa xây biến số, chưa lập dàn ý, chưa sửa protocol, dictionary, SIM, bảng, `library.bib`. Chưa mở lại Phase B. Chưa đánh STALE.
- `2027-01-01`: A-T12 chủ nhiệm chấp nhận 15 nguồn đã xác minh, không dùng 8 nguồn chưa xác minh. Lập kế hoạch biến số, phân tích và trình bày vòng mới trên store. Phác đồ thuốc và ngưỡng KP-5 vẫn TODO. Chưa sửa dictionary, SIM, bảng, `library.bib`. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T13 ghi nguyên văn ý chủ nhiệm về phác đồ, nhóm lý do dừng điều trị, điều kiện hồi cứu, định nghĩa đoạn xa, cách đo cỡ sỏi, cách đo đau và cách đếm giảm đau. Thời gian dùng thuốc, ngưỡng vận hành, tên thuốc giảm đau, liều và cách ghi tiến cứu vẫn TODO. Ba điểm lệch còn mở. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T14 ghi nguyên văn ý chủ nhiệm về thời gian dùng thuốc, ngưỡng dừng điều trị, loại hồi cứu khi không có CT, ngày tiểu ra sỏi không xác nhận hết sỏi, và voltarel. Đề xuất creatinin KDIGO chưa khóa. Điểm mẫu số hồi cứu với kết cục đã khóa còn mở. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T15 ghi chủ nhiệm chấp nhận creatinin KDIGO, đơn vị µmol/l, không thêm tiêu chí nước tiểu; mức nền lấy lúc nào vẫn TODO. Tiến cứu giữ người không có CT sau 1 tháng trong mẫu số; hồi cứu loại người không có CT. NKTN và thang độ thận giãn vẫn TODO. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T16 ghi chủ nhiệm đổi: cả hồi cứu và tiến cứu không có CT thì loại khỏi nghiên cứu; đái ra sỏi là biến phân tích thêm, không đánh giá kết cục. Ghi ĐỀ XUẤT NKTN, thang thận giãn và cách ghi creatinin, chưa khóa. Nguồn đề xuất không đưa vào `library.bib`. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T17 ghi chủ nhiệm chấp nhận ba đề xuất: NKTN theo cấy khuẩn nước tiểu dương tính, không khóa ngưỡng CFU; thang SFU độ 0 đến 4, dừng khi độ 2 trở lên, cách đọc trên CT còn mở; giữ creatinin, mức nền là số gần nhất nếu hồ sơ có, thiếu số thì ghi thiếu. Nguồn đề xuất không đưa vào `library.bib`. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T18 ghi nguyên văn lời chủ nhiệm: Đề xuất cho tôi: nếu siêu âm hoặc CT có bằng chứng kết luận thận giãn độ 2 thì dừng. Ghi ĐỀ XUẤT đọc độ SFU, chưa khóa. Không bịa nguồn mới. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T19 ghi chủ nhiệm chấp nhận đề xuất đọc độ thận giãn. Đã chốt bốn điểm: dừng khi báo cáo siêu âm hoặc CT kết luận độ SFU 2 trở lên; chỉ lấy kết luận đã ghi; một phương tiện đủ để dừng; báo cáo không ghi độ thì ghi thiếu độ. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T20 ghi nguyên văn ý: 1 tháng tính từ thời điểm NB khám được cho dùng thuốc; CT hệ tiết niệu thường quy không tiêm thuốc cản quang; sỏi 2 bên loại vì có chỉ định ngoại khoa. Không đổi 1 tháng thành 30 ngày hay tháng lịch. Lời 4 tuần (30 viên) giữ nguyên; điểm lệch mốc còn mở. Không áp không cản quang sang siêu âm. Can thiệp khi mới có chỉ định vẫn TODO. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T21 ghi nguyên văn ý: NB mới có chỉ định can thiệp nhưng NB không muốn chỉ định ngoại khoa (chấp nhận nguy cơ và đồng ya tham gia) vẫn tuyển vào nghiên cứu; Tôi nghĩ 4 tuần và 30 viên thì lấy mốc 30 viên, NB hết thuốc đi khám lại chụp CT để xác định. Chữ “đồng ya” giữ nguyên. Không đổi tiêu chuẩn loại sỏi hai bên. Không đổi mốc 30 viên thành 30 ngày hay tháng lịch. Lời cũ không xóa. Phần còn khác chữ với lời 1 tháng ghi còn mở. TODO tính can thiệp khi chỉ có chỉ định giữ nguyên lúc đó. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T22 ghi nguyên văn: Đương nhiên không tính vì NB chưa được can thiệp ngoại khoa. Chỉ định chưa làm thủ thuật không tính vào kết cục cần can thiệp. Chỉ tính khi đã được can thiệp ngoại khoa. Tuyển vào nghiên cứu khác với tính là đã can thiệp. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T23 ghi câu đã hỏi: hết sỏi được xác nhận bằng CT sau khi hết 30 viên, và chữ “1 tháng” chỉ còn là cách gọi của mốc đó. Chủ nhiệm trả lời: Đúng. Giữ nguyên văn lời cũ. Kết cục đã khóa không xóa. Cách đo mốc xác nhận theo 30 viên. Không đổi 1 tháng thành 30 ngày hay tháng lịch. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T24 ghi câu đã hỏi về hồi cứu và phác đồ. Chủ nhiệm trả lời: “Đúng: hồi cứu chỉ nhận người có dùng thuốc đó.” Hồi cứu chỉ nhận người dùng đúng phác đồ tamsulosin 0,4 mg, uống 1 viên mỗi ngày, buổi sáng. Lời cũ “thuốc có tamsulosin” giữ nguyên. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T25 ghi nguyên văn ý: Tuổi: chỉ tính >= 18 tuổi; Sỏi: kth dưới 10mm; Danh mục can thiệp (đề xuất cho tôi). Không chọn ngày tính tuổi. Không đổi “dưới 10 mm” thành “≤ 10 mm”. Đề xuất danh mục bốn mục, chỉ gồm can thiệp đã làm, chưa khóa. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T26 ghi chủ nhiệm không chấp nhận đề xuất bốn mục. Khi được hỏi duyệt danh mục, chủ nhiệm trả lời nguyên văn: “Mổ mở lấy sỏi; nội soi lấy sỏi; đặt stent JJ”. Không thêm mục ngoài ba mục. Không gộp tán sỏi ngoài cơ thể vào nội soi lấy sỏi. Thủ thuật không khớp ba mục còn mở. Đặt stent JJ có tính vào kết cục cần can thiệp lấy sỏi hay chỉ ghi nhận: còn mở. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T27 ghi câu đã hỏi: đặt stent JJ mà chưa lấy sỏi có tính vào kết cục cần can thiệp lấy sỏi không? Chủ nhiệm trả lời: “Có tính”. Áp: đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp. Giữ danh mục đã ghi. Không tự thêm thủ thuật khác. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T28 ghi nguyên văn: “Tuổi tính trên emr, sỏi >10 ví dụ 10,1 cung. Loại”. Chữ “cung” giữ đúng chữ đã viết; ý là cũng loại. Tuổi tính trên EMR; giữ chỉ tính >= 18; không chọn ngày tính tuổi. Sỏi > 10, ví dụ 10,1, cũng loại; giữ “kth dưới 10mm”; lúc đó sỏi đúng 10 mm còn mở; không đặt cách làm tròn ngoài ví dụ 10,1. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T29 ghi câu đã hỏi: sỏi đúng 10 mm thì nhận hay loại? Chủ nhiệm trả lời: “Nhận”. Áp: sỏi đúng 10 mm thì nhận. Giữ nguyên văn “kth dưới 10mm” và “sỏi >10 ví dụ 10,1 cũng loại”. Không đổi cách đo kích thước lớn nhất trên CT. Ngày lấy tuổi trên EMR và cách làm tròn ngoài ví dụ 10,1 còn TODO. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T30 ghi câu đã hỏi: tuổi trên hồ sơ điện tử lấy tại ngày nào? Chủ nhiệm trả lời: “Lấy tại thời điểm khám dùng thuốc”. Áp: tuổi trên EMR lấy tại thời điểm khám dùng thuốc. Giữ lời cũ: chỉ tính >= 18 tuổi; tuổi tính trên EMR. Không tự chọn cách tính năm tuổi tròn. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T31 ghi các mục đo lường còn lại. Đã chốt: năm tuổi tròn trên hồ sơ điện tử; làm tròn cỡ sỏi đến 0,1 mm; khác ngày thì ngày bắt đầu là ngày dùng thuốc; xác nhận hết sỏi bằng kết luận bác sĩ chẩn đoán hình ảnh; từ 2025 đến 12/2026 hồi cứu, từ 01/2027 tiến cứu, không thêm ngày bắt đầu năm 2025; bệnh viện có hẹn được CT sau khi hết 30 viên. Đang chờ làm rõ: “lấy phim gần mốc 30 ngày nhất”, không khóa 30 ngày lịch; “Chưa hiểu câu hỏi” về thời gian đến CT; “Có” kèm ví dụ, không khóa thu thập biến cố không dẫn đến dừng. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T32 ghi ba đề xuất chủ nhiệm đã chọn. Chọn phim: ngày chụp gần nhất với ngày hết 30 viên; bằng nhau thì lấy phim chụp sau; “30 ngày” chỉ là tên mốc hết 30 viên. Thời gian đến CT: ngày chụp trừ ngày dùng thuốc; tính cho mọi người đã có phim CT sau điều trị, kể cả khi phim còn sỏi. Có thu thập biến cố không dẫn đến dừng; đau quá mức và nhiễm khuẩn tiết niệu vẫn thuộc nhóm dừng đã chốt; không muốn điều trị nội khoa ghi là không tiếp tục; chưa lập danh mục cố định tác dụng phụ. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T33 sửa mục đang chờ làm rõ. Giữ nguyên văn lời cũ. Điểm 4, 6 và 8 đã được chốt bằng ba đề xuất chủ nhiệm chọn. Không đổi quy tắc đã chốt. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T34 ghi chín câu trả lời. Đã chốt: loại khỏi nghiên cứu khi kết luận phim không rõ; hồi cứu từ tháng 01/2025; đánh dấu mất theo dõi khi đã có CT mà không liên lạc lại được; có so sánh giữa các nhóm theo đúng ví dụ chủ nhiệm nêu, không tự chọn kiểm định. Còn mở: “Ghi thêm”; “Chắc chắn đủ”. ĐỀ XUẤT chưa khóa: mã nghiên cứu; một lý do chính; ngưỡng đau không kiểm soát. Không giữ số 5 như quy tắc đã chốt. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T35 ghi ba đề xuất chủ nhiệm đã chọn. Mã nghiên cứu `NC-` và bốn chữ số; không dùng họ tên, số hồ sơ hay địa chỉ; bảng đối chiếu ngoài bộ phân tích và ngoài Git. Một lý do chính: nhiễm khuẩn, rồi đau không kiểm soát, rồi chức năng thận xấu đi; can thiệp ghi riêng. Đau không kiểm soát: nhập viện điều trị vì đau, và quá 2 lần đặt voltarel trong ngày; giữ nguyên văn lời cũ có số 5, không áp số 5. Giữ mở “Ghi thêm” và “Chắc chắn đủ”. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T36 ghi hai mục chủ nhiệm làm rõ. Thủ thuật đã làm không khớp ba mục ghi là “Can thiệp khác”; không thêm tên thủ thuật cụ thể. Giới lấy từ hồ sơ; hồ sơ luôn có giới; không đặt quy tắc khi thiếu giới. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T37 sửa câu cũ còn nói chủ nhiệm chưa nói khi lời sau đã chốt. Giữ nguyên văn lời cũ. Không đổi quy tắc. Không tự điền TODO còn lại. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T38 ghi bốn câu chủ nhiệm trả lời. Đã chốt: chỉ xác nhận hết sỏi dựa vào CT; không có CT thì chưa tính hết sỏi dù đã đái ra sỏi; không thêm tiêu chuẩn chọn hoặc loại. Còn mở: “Nếu là bn hồi cứu thì có gì ghi cái đó”. Đề xuất kiểm định chưa khóa. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T39 ghi lời “Đúng”: người hồi cứu đã có phim CT, dù được đánh dấu mất theo dõi, vẫn vào mẫu phân tích kết cục. Ghi những gì hồ sơ còn có. Phần tiến cứu: chủ nhiệm chưa nói. Đề xuất kiểm định chưa khóa. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T40 ghi hai mục chủ nhiệm chọn. Kiểm định: “Đồng ý đề xuất Chi-square và Fisher exact”. Không đặt ngưỡng p; không bịa p; không đặt con số tần số. Mất theo dõi tiến cứu: “Có, giống người hồi cứu”. Chỉ còn chờ duyệt bộ biến và bộ bảng. Bước biến chưa đóng. Chưa sửa dictionary, SIM, bảng, `library.bib`, protocol. Chưa lập dàn ý. Chưa đánh STALE.
- `2027-01-01`: A-T41 ghi chủ nhiệm duyệt bộ biến và mười tiêu đề bảng. Câu trên form: “Duyệt bộ biến và mười tiêu đề bảng”. Không đổi nội dung đã duyệt. Hồ sơ không còn mục đo lường chờ làm rõ. Bước biến vòng làm lại đã duyệt. Chưa lập dàn ý. Chưa đóng Phase A. Chưa mở phase khác. Chưa sửa dictionary, SIM, bảng kết quả, `library.bib`, protocol. Chưa đánh STALE.
- `2027-01-01`: A-T42 cập nhật protocol vòng mới theo nội dung đã duyệt. Chưa lập dàn ý. Chưa đóng Phase A. Khóa cũ đánh STALE. Không mở khóa. Chưa sửa dictionary, SIM, bảng kết quả, `library.bib`.
- `2027-01-02`: A-T43 ghi hai mục tiêu nguyên văn, viết lại đặt vấn đề theo nguồn đã xác minh, ghi mốc chọn phim khi dừng thuốc trước viên thứ 30, và không tính hết sỏi trên phim sau khi đã lấy sỏi là đào thải do điều trị nội khoa. Không đổi tiêu đề bảng. Chưa lập dàn ý. Chưa đóng Phase A. Khóa cũ vẫn STALE. Không mở khóa.
- `2027-01-02`: A-T44 gỡ câu vận hành “Bỏ mục tiêu chung trùng tên đề tài. Chỉ còn hai mục tiêu, ghi nguyên văn lời chủ nhiệm đã duyệt” khỏi phần mục tiêu của đề cương và p1. Giữ nguyên văn hai mục tiêu. Không đổi quy tắc đo. Chưa lập dàn ý. Chưa đóng Phase A.
- `2027-01-02`: A-T45 ghi năm điểm chủ nhiệm chọn: tiến cứu hết tháng 08/2027; CT đầu vào nhóm tiến cứu; loại khi tự dùng quá 30 viên; tuyển liên tiếp không tính cỡ mẫu; không xếp đau không làm dừng điều trị vào mục tiêu. Không đổi tiêu đề bảng. Chưa lập dàn ý. Chưa đóng Phase A. Khóa cũ vẫn STALE. Không mở khóa.
- `2027-01-02`: A-T46 lập dàn ý đề cương chi tiết vòng mới từ protocol và hồ sơ biến đã duyệt. Chưa đóng Phase A. Không mở khóa. Không sửa dictionary, SIM, `library.bib`.
- `2027-01-02`: A-T47 viết lại đặt vấn đề và thêm dàn ý tổng quan tài liệu trên dàn ý vòng mới. Giữ hai mục tiêu và mười tiêu đề bảng. Chưa đóng Phase A. Không mở khóa. Không sửa dictionary, SIM, `library.bib`.
- `2027-01-02`: A-T48 rút gọn đặt vấn đề cho liền mạch. Mỗi mục tiêu chỉ ghi một lần. Tổng quan vẫn đứng trước phương pháp. Chưa đóng Phase A. Không mở khóa. Không sửa dictionary, SIM, `library.bib`.
- `2027-01-02`: A-T48 sửa đặt vấn đề: tần suất theo thực hành tiết niệu chung; khoảng trống gắn với tài liệu đã tìm; câu hỏi tư vấn về hết sỏi không lấy sỏi hoặc phải dừng hay can thiệp; can thiệp thuộc hiệu quả. Chưa đóng Phase A.
