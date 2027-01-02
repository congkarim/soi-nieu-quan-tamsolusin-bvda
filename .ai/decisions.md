# Nhật ký quyết định kiến trúc

Chỉ ghi quyết định dài hạn đã được chốt. Không ghi giả định chưa chốt.


## ADR-001 — Áp dụng AI Project OS v1.0.0

- ID: `ADR-001`
- Ngày: `2026-08-03`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Dự án cần khung quản lý agent có nguồn sự thật trong repository. Yêu cầu bắt buộc dùng `congkarim/ai-project-os`.

### Các phương án

- Dùng AI Project OS `v1.0.0` qua script cài đặt chính thức.
- Sao chép thủ công starter mà không qua script.
- Tự thiết kế hệ thống quản lý riêng.

### Phương án được chọn

Dùng AI Project OS `v1.0.0` và cài bằng `scripts/install.sh` (dry-run trước, không `--overwrite`).

### Lý do

Đúng quy ước chính thức; có dry-run và chính sách không ghi đè; tránh lệch phiên bản.

### Hệ quả

- Nguồn sự thật nằm ở `AGENTS.md` và `.ai/*`.
- Commit theo mẫu `[P<phase>-T<task>] ...`.
- Không tạo file trạng thái trùng vai trò ở thư mục gốc.

### Điều kiện xem xét lại

Khi có phiên bản AI Project OS mới được dự án quyết định nâng cấp, hoặc khi schema tài liệu thay đổi không tương thích.


## ADR-002 — Nguyên tắc nội dung và dữ liệu nghiên cứu

- ID: `ADR-002`
- Ngày: `2026-08-03`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Dự án luận văn dễ bị agent bịa số liệu/tài liệu và dễ lộ dữ liệu định danh nếu không có ràng buộc rõ.

### Các phương án

- Cho phép suy diễn nội dung nghiên cứu để “đầy đủ tài liệu”.
- Cấm bịa nội dung; đánh dấu thông tin thiếu; bảo vệ dữ liệu gốc và định danh.

### Phương án được chọn

Cấm bịa nội dung nghiên cứu; đánh dấu `TODO: Cần người dùng cung cấp` / `CHƯA XÁC MINH`; dữ liệu gốc bất biến; không commit định danh; `.gitignore` bảo vệ raw/secret/build.

### Lý do

An toàn khoa học và đạo đức nghiên cứu; giữ khả năng kiểm chứng.

### Hệ quả

- Markdown là nguồn nội dung chính (định hướng).
- BibTeX/script phân tích là nguồn tham chiếu/kết quả khi được tạo ở phase phù hợp.
- Pipeline PDF/DOCX cụ thể chưa chốt đến khi có mẫu đơn vị đào tạo.

### Điều kiện xem xét lại

Khi đơn vị đào tạo bắt buộc quy trình/tool khác đã được người dùng xác nhận bằng văn bản/mẫu chính thức.


## ADR-003 — Mẫu trình bày luận văn (thích ứng BSNT/ĐHYHN)

- ID: `ADR-003`
- Ngày: `2026-08-03`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Người dùng xác nhận luận văn trình bày giống luận văn thạc sĩ/BSNT ĐHYHN, nhưng thay tên cơ quan và không có người hướng dẫn.

### Các phương án

- Dùng nguyên mẫu ĐHYHN (kể cả tên trường và người hướng dẫn).
- Thích ứng hình thức BSNT/Thạc sĩ: thay cơ quan; bỏ người hướng dẫn.
- Tự thiết kế mẫu bệnh viện hoàn toàn mới.

### Phương án được chọn

Giữ cấu trúc/font/lề/trích dẫn theo `templates/Quy-dinh-LV-BSNT.pdf`; trên bìa và phụ bìa dùng **SỞ Y TẾ HÀ NỘI / BỆNH VIỆN ĐA KHOA ĐÔNG ANH** thay cho Bộ/Trường ĐHYHN; **không ghi người hướng dẫn**.

### Lý do

Đúng xác nhận của người dùng; vẫn tái sử dụng quy định hình thức đã có file gốc.

### Hệ quả

- Front matter và pipeline Phase 7–9 phải bỏ mục người hướng dẫn.
- Logo ĐHYHN trên mẫu gốc **không** dùng; dùng `templates/branding/logo-bvdk-dong-anh.jpg` cho nhận diện BVĐK Đông Anh.
- Logo Sở Y tế Hà Nội: `TODO: Cần người dùng cung cấp` nếu bắt buộc trên bìa.
- Tóm tắt quy định gốc vẫn tham chiếu; phần thích ứng dự án ghi trong context và ADR này.

### Điều kiện xem xét lại

Khi cơ quan ban hành mẫu chính thức khác, hoặc yêu cầu lại có người hướng dẫn.


## ADR-004 — Gói nộp gồm bài báo và luận văn

- ID: `ADR-004`
- Ngày: `2026-08-03`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Người dùng xác nhận bản nộp cuối có cả bài báo và luận văn.

### Các phương án

- Chỉ luận văn.
- Chỉ bài báo.
- Cả bài báo và luận văn.

### Phương án được chọn

Gói nộp gồm **bài báo** và **luận văn** (luận văn theo ADR-003).

### Lý do

Xác nhận trực tiếp từ người dùng.

### Hệ quả

- Roadmap Phase 7–9 cần đầu ra riêng cho manuscript bài báo và luận văn (cùng nguồn kết quả nghiên cứu; không duy trì hai bộ số liệu lệch nhau).
- Tạp chí đích: **Tạp chí Nghiên cứu Y học**.
- Thể lệ: `templates/tap-chi-nghien-cuu-y-hoc.pdf`; tóm tắt `docs/requirements/tom-tat-the-le-bai-bao.md`.

### Điều kiện xem xét lại

Khi cơ quan thay đổi thành phần hồ sơ nộp, hoặc đổi tạp chí đích.


## ADR-005 — An toàn dữ liệu nghiên cứu y khoa

- ID: `ADR-005`
- Ngày: `2026-08-04`
- Cập nhật: `2026-08-26` (generalize — bỏ ràng buộc nhi khoa/hồi cứu)
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Mọi đề tài y khoa dùng khung này đều có rủi ro lộ định danh khi tiếp nhận raw/HIS/Excel hoặc file thống kê. Cần SOP chung trước Phase C (biến số & dữ liệu), không gắn một chuyên khoa hay thiết kế cụ thể.

### Các phương án

- Chỉ dựa nguyên tắc chung ADR-002.
- Bổ sung SOP vận hành + `.gitignore` siết + checklist trước commit (áp dụng mọi đề tài y khoa).

### Phương án được chọn

SOP tại `docs/quality/quy-tac-an-toan-nghien-cuu.md`; siết `.gitignore` (raw, sensitive, interim, sim CSV, file thống kê/SQL/DICOM thường gặp); checklist trước commit liên quan dữ liệu. Đề tài cụ thể có thể bổ sung phụ lục SOP riêng; không sửa ADR-005 thành ràng buộc chuyên khoa.

### Lý do

Template phải tái dùng được cho mọi chủ đề; quy tắc ẩn danh / không commit raw là phổ quát.

### Hệ quả

- Mapping mã nghiên cứu ↔ hồ sơ gốc lưu ngoài Git.
- `data/raw/`, `data/sensitive/`, `data/interim/`, `data/sim/**` (trừ README) không commit mặc định.
- Phụ lục danh sách BN (nếu có) theo mẫu đơn vị đào tạo (không họ tên đầy đủ).
- Agent và người dùng đối chiếu checklist trong SOP trước khi stage file dữ liệu.

### Điều kiện xem xét lại

Khi cơ quan ban hành SOP dữ liệu khác, hoặc khi bắt đầu thu thập/export thật phát sinh định dạng chưa cover.


## ADR-006 — Pipeline Markdown → DOCX/PDF (Word-first)

- ID: `ADR-006`
- Ngày: `2026-08-04`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Cần pipeline xuất luận văn và bài báo từ một nguồn nội dung. Mẫu LV và thể lệ Tạp chí Nghiên cứu Y học nghiêng Microsoft Word. Máy phát triển có Pandoc và LibreOffice; chưa có TeX engine trong PATH.

### Các phương án

- LaTeX-first → PDF; DOCX phụ.
- Markdown → Pandoc DOCX (chính); PDF từ DOCX qua LibreOffice khi cần.
- Soạn trực tiếp DOCX, bỏ Markdown nguồn.

### Phương án được chọn

Markdown là nguồn sự thật; **Pandoc → DOCX** là đầu ra chính cho luận văn và bài báo; **LibreOffice (`soffice`)** chuyển DOCX → PDF khi cần bản in; LaTeX không dùng mặc định.

### Lý do

Khớp yêu cầu Word của tạp chí và hình thức BSNT/WinWord; tận dụng công cụ đã có; giữ một nguồn Markdown.

### Hệ quả

- Không duy trì bản thảo DOCX độc lập làm nguồn.
- Tinh chỉnh style (reference.docx, lề, font) thuộc Phase 9.
- BibTeX/CSL và script xuất tự động chốt dần ở phase sau.
- Hướng dẫn: `docs/requirements/pipeline-lam-viec.md`.

### Điều kiện xem xét lại

Khi bắt buộc dùng LaTeX, hoặc Pandoc/LibreOffice không đáp ứng mẫu chính thức, hoặc đơn vị yêu cầu toolchain khác.


## ADR-007 — Phân tích thống kê bằng Python (không dùng SPSS)

- ID: `ADR-007`
- Ngày: `2026-08-04`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Trước đây ghi nhận SPSS 25 theo thông tin ban đầu. Người dùng yêu cầu đổi sang công cụ phân tích và thống kê bằng Python.

### Các phương án

- Giữ SPSS 25.
- Dùng Python cho toàn bộ phân tích/thống kê và xuất bảng–hình.
- Dùng R hoặc hỗn hợp SPSS + Python.

### Phương án được chọn

**Python** là toolchain phân tích thống kê chính; **không dùng SPSS 25** cho pipeline dự án.

### Lý do

Xác nhận trực tiếp từ người dùng; khớp nguyên tắc script tái lập và một nguồn kết quả đưa vào Markdown.

### Hệ quả

- Script phân tích nằm dưới `analysis/scripts/` (tạo khi có task tương ứng).
- Bảng/hình trong luận văn và bài báo xuất từ script Python (hoặc output do script tạo), không sửa số tay lệch nguồn.
- Dependency Python sẽ được pin (`requirements.txt` / lock) ở task thiết lập môi trường phân tích. Hiện máy có `pandas`/`numpy`; `scipy`/`statsmodels`/`matplotlib` chưa cài đủ.
- `.gitignore` vẫn chặn `.sav`/`.spv` phòng nhận file từ nguồn khác — không có nghĩa dùng SPSS.

### Điều kiện xem xét lại

Khi người dùng hoặc cơ quan bắt buộc phần mềm thống kê khác.


## ADR-008 — Chính sách chọn năm và tỷ lệ tài liệu tiếng Việt (Phase 2)

- ID: `ADR-008`
- Ngày: `2026-08-04`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Cần quy tắc rõ khi tổng hợp y văn: tránh bỏ sót tài liệu kinh điển vì hạn năm, đồng thời ưu tiên bằng chứng kỹ thuật gần đây; đảm bảo tỷ lệ tiếng Việt tối thiểu theo yêu cầu người dùng.

### Các phương án

- Hạn một mốc năm chung cho mọi loại tài liệu.
- Phân tầng: kinh điển không hạn năm; tài liệu liên quan kỹ thuật từ 2020; không hạn số lượng; tiếng Việt ≥ 20% danh mục cuối.
- Không quy định tỷ lệ ngôn ngữ.

### Phương án được chọn

Phân tầng năm + không hạn số lượng + tiếng Việt ≥ 20% danh mục cuối cùng được dùng/trích dẫn. Chi tiết: `references/chien-luoc-tim-kiem.md`.

### Lý do

Khớp chỉ đạo người dùng (`2026-08-04`); cân bằng nền tảng lý thuyết và cập nhật kỹ thuật; bắt buộc có bằng chứng trong nước.

### Hệ quả

- Source log / evidence matrix phải gắn nhãn `kinh_dien` | `ky_thuat`.
- Trước đóng Phase 2 phải kiểm tra tỷ lệ tiếng Việt.
- Tài liệu người dùng nộp qua `references/inbox/` theo `references/HUONG-DAN-NOP-TAI-LIEU.md`.

### Điều kiện xem xét lại

Khi đơn vị đào tạo / tạp chí áp đặt hạn năm hoặc tỷ lệ ngôn ngữ khác; hoặc khi thiếu nguồn tiếng Việt sau tìm kiếm đầy đủ trên cổng đã chốt.

### Waiver đề tài này — B-T7

Ngày `2026-12-31`. Người dùng chấp nhận đóng cổng Phase B của đề tài này dù danh mục đã xác minh có 3/30 nguồn tiếng Việt = 10%, dưới mức ≥ 20%. Waiver chỉ áp dụng cho lần đóng cổng này. Không đổi quy tắc ADR-008 thành mức mới. Không thêm nguồn chưa xác minh để đủ tỷ lệ.


## ADR-009 — Hai profile xuất bản PRE_DATA / FINAL_REAL_DATA và ý nghĩa “DONE khung”

- ID: `ADR-009`
- Ngày: `2026-08-04`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Người dùng yêu cầu luận văn hoàn chỉnh về hình thức trước khi có dữ liệu thật. Phase 5–7 trước đó ghi `DONE` ở mức khung/demo, dễ hiểu nhầm đã thu thập và phân tích thật. Cần tách trạng thái sẵn sàng khung khỏi thực thi trên dữ liệu nghiên cứu.

### Các phương án

- Tiếp tục QC Phase 8 như thể Phase 5–7 đã hoàn tất thực tế.
- Rebaseline: phân biệt “khung đã thiết kế” và “đã chạy dữ liệu thật”; dùng hai profile build từ cùng nguồn Markdown.
- Tạo bản thảo DOCX độc lập song song với Markdown.

### Phương án được chọn

1. Hai profile build: `PRE_DATA` (bản in thử; ô số liệu trống; không dùng số demo) và `FINAL_REAL_DATA` (chỉ khi run `REAL_PROCESSED`, cross-check PASS, không còn slot bắt buộc).
2. Roadmap ghi rõ Phase 5–6 thực thi chờ dữ liệu thật; Phase 7 hiện là bản thảo trước dữ liệu.
3. Hợp đồng kết quả có output key; luận văn và bài báo cùng đọc output đã khóa.
4. Đặc tả và work package: `docs/quality/bao-cao-ra-soat-va-ke-hoach-tai-cau-truc-truoc-du-lieu.md` (đã duyệt `2026-08-04`).

### Lý do

Khớp yêu cầu người dùng; tránh số giả; giữ một nguồn nội dung (ADR-006/007); làm rõ cổng `READY_FOR_REAL_DATA`.

### Hệ quả

- Không điền số demo vào `PRE_DATA` hay `FINAL_REAL_DATA`.
- Task QC cũ P8-T2–T5 hoãn đến khi có kết quả thật / sau WP6 tùy phạm vi.
- Thứ tự tái cấu trúc: WP0 → WP1 → WP2∥WP3 → WP4 → WP5 → WP6 → (dữ liệu) → WP7.
- Cần `manuscript/main.md`, reference/CSL và pipeline bảng theo đúng đơn vị BN/cuộc mổ/bên.

### Điều kiện xem xét lại

Khi đơn vị đào tạo bắt buộc định dạng/tool khác; hoặc khi người dùng chốt thay đổi bộ bảng Chương 3 / SAP trước khi khóa WP1.


## ADR-010 — Định dạng luận văn: lề BSNT, hệ LV_*, post-process DOCX

- ID: `ADR-010`
- Ngày: `2026-08-05`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Cần xuất DOCX/PDF sẵn sàng in đóng quyển. Mẫu đề cương `de_cuong_TVB-01-trocart-v01.docx` dùng lề 2,54 cm, không khung bìa, Heading theme xanh. Quy định BSNT (ADR-003) và người dùng đã chốt **bộ lề B**. Pandoc `reference.docx` một mình không đủ khung trang theo section và số trang hai chế độ.

### Các phương án

- Sao chép hình thức mẫu đề cương (lề 2,54; không khung).
- Chỉ chỉnh tay trong Word sau mỗi lần build.
- Config YAML + `reference.docx` (style `LV_*`) + script post-process sau Pandoc (lề BSNT).

### Phương án được chọn

1. Lề cố định (cm): trên **3,5** / dưới **3,0** / trái **3,5** / phải **2,0**; gutter 0 — khai báo tại `templates/format-luan-van.yaml`.
2. Hệ style `LV_*` trong `templates/reference-luan-van.docx` (Times New Roman, đen, body 13 pt, giãn 1,5).
3. `scripts/format_docx.py` sau Pandoc: khung bìa (`pgBorders` section 0), tách section, số trang (La Mã front matter / Ả Rập từ Đặt vấn đề), map style, keep-with-next, widow/orphan, bảng `cantSplit`.
4. Mẫu TVB-01 chỉ là tham chiếu cấu trúc đề cương — xem `docs/requirements/phan-tich-mau-de-cuong-tvb-01.md`.

### Lý do

Khớp ADR-003/BSNT và yêu cầu in đóng quyển; một bộ thông số không đổi tùy ý; tái lập được qua script.

### Hệ quả

- Build PRE_DATA / Phase 9 gọi post-process trước khi (tuỳ chọn) chuyển PDF.
- Không dùng màu Heading theme Word của mẫu đề cương.
- Codebook phụ lục theo dictionary Python (ADR-007), không gắn SPSS làm chuẩn dự án.

### Điều kiện xem xét lại

Khi hội đồng/đơn vị ban hành quy định lề/font khác đã xác nhận bằng văn bản.

### Bổ sung sau rà soát PRE_DATA (`2026-08-05`)

- Cỡ chữ thống nhất **14 pt**.
- Số trang **giữa–dưới** (footer); chỉ đánh từ Đặt vấn đề đến hết kết luận; **không** đánh TLTK/phụ lục.
- Bỏ phụ bìa; tóm tắt VI/EN chỉ thuộc bài báo; mục lục Pandoc sau front matter.
- Chi tiết sửa: `docs/quality/ke-hoach-sua-sau-ra-soat-pre-data.md`.


## ADR-019 — Skill rà soát luận văn cho Cursor và Codex

- ID: `ADR-019`
- Ngày: `2026-08-13`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Repo cần skill rà soát/biên tập luận văn y khoa (`medical-thesis-review`) dùng được trên cả Cursor và Codex. Cursor đọc `.cursor/skills/`; Codex đọc `.agents/skills/` (không đọc `.cursor/skills/`). Đã có skill văn phong `.cursor/skills/van-phong-hoc-thuat/` (chỉ Cursor).

### Các phương án

- Cài skill cấp user (`~/.cursor/skills/`, `~/.codex/skills/`, `~/.agents/skills/`).
- Copy nội dung skill vào từng thư mục tool (dễ lệch bản).
- Một nguồn trong repo; symlink tương đối vào đúng đường dẫn từng tool.

### Phương án được chọn

1. Nguồn: `medical-thesis-review-skill/medical-thesis-review/` (không sửa `SKILL.md` khi cài).
2. Codex: `.agents/skills/medical-thesis-review` → symlink tới nguồn.
3. Cursor: `.cursor/skills/medical-thesis-review` → symlink tới cùng nguồn.
4. `AGENTS.md` chứa snippet kích hoạt skill và phân vai với `van-phong-hoc-thuat`.
5. Không cài cấp user; không mở Phase 9.

### Lý do

Một lõi skill; mỗi tool đọc đúng path chính thức; tránh lệch bản giữa Cursor và Codex.

### Hệ quả

- Rà soát/phản biện chương đã có: `medical-thesis-review` (PLAN-FIRST).
- Soạn đoạn mới / kiểm soát văn phong: `van-phong-hoc-thuat`.
- Khi trùng: toàn vẹn khoa học của `medical-thesis-review` trước; checklist văn phong khi viết lại câu chữ.

### Điều kiện xem xét lại

Khi Cursor/Codex đổi đường dẫn discovery skill; khi cần cài `van-phong-hoc-thuat` sang Codex; khi tách skill cá nhân khỏi repo.


## ADR-020 — Skill bố cục luận văn cho Cursor và Codex

- ID: `ADR-020`
- Ngày: `2026-08-14`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Phase 9 cần chỉnh bố cục bản in FINAL theo từng khối (bìa → phụ lục) và đóng gói thành skill tái sử dụng cho đề tài khác. Cursor đọc `.cursor/skills/`; Codex đọc `.agents/skills/`. Đã có mẫu một-lõi-symlink ở ADR-019.

### Các phương án

- Chỉ sửa ad-hoc `format_docx.py` / YAML mà không skill.
- Copy skill vào từng tool (dễ lệch).
- Một nguồn trong repo; symlink tương đối (giống ADR-019).

### Phương án được chọn

1. Nguồn: `bo-cuc-luan-van-skill/bo-cuc-luan-van/` (không sửa `SKILL.md` khi cài).
2. Codex: `.agents/skills/bo-cuc-luan-van` → symlink tới nguồn.
3. Cursor: `.cursor/skills/bo-cuc-luan-van` → symlink tới cùng nguồn.
4. `AGENTS.md` phân vai: nội dung → `medical-thesis-review`; văn phong → `van-phong-hoc-thuat`; **bố cục bản in → `bo-cuc-luan-van`**.
5. Phạm vi mặc định: chỉ luận văn; bài báo để sau.
6. Ràng buộc: layout-only; sửa theo 4 lớp (Markdown cấu trúc / build / reference.docx / YAML+post-process); PLAN-FIRST; Bước 0 dò pipeline khi áp dụng đề tài khác.

### Lý do

Tách rõ nội dung khoa học khỏi hình thức in; một lõi skill cho hai tool; tái lập được qua script inspect/gate.

### Hệ quả

- Chuỗi task P9-T2.x sửa từng khối theo skill.
- Gate `check_layout_only.py` sau mỗi rebuild.
- Skill v0.1 lúc scaffold; **đã chốt v1.0** sau rà soát bản in FINAL (`2026-08-14`, P9-T2.13).
- **Skill v1.1** (`2026-08-15`, P9-T2.1 front-matter + số trang): đóng gói quy ước bìa / chữ ký / danh mục 2 cột / mục lục có số / pipeline PDF→fill→PDF; reference `front-matter-va-so-trang.md`. Mô hình một-lõi-symlink **không đổi**.
- Override đề tài này (ghi trong skill, không đổi BSNT gốc): `page_number.position: bottom_right`; mục lục chỉ Đặt vấn đề → Kết luận/kiến nghị; không số trang trên front/TOC/danh mục/TLTK/phụ lục; bỏ danh mục đối tượng trống.
- **Skill v1.2** (`2026-08-15`, P9-T2.1 bảng + TOC + CHƯƠNG 5): bảng nghiên cứu (autofit khung chữ, cột số cố định, `vMerge` cột 1, keep caption→ghi chú→bảng); mục lục strip bullet (`numPr`) + thụt cấp; KL/KN = `CHƯƠNG 5` (+ 5.1/5.2); reference `bang-nghien-cuu-va-muc-luc.md`. Mô hình một-lõi-symlink **không đổi**.

### Điều kiện xem xét lại

Khi mở rộng skill sang bài báo NCYH; khi Cursor/Codex đổi đường dẫn discovery; khi đổi toolchain xuất bản (không còn Word-first); khi đổi vị trí số trang / phạm vi mục lục / đánh số KL/KN so với override v1.1–v1.2 trên đề tài này.


## ADR-000 — Mẫu quyết định

- ID: `ADR-000`
- Ngày: `—`
- Trạng thái: `HỦY` (chỉ giữ làm mẫu cấu trúc; không phải quyết định dự án)

### Bối cảnh

Mẫu từ starter AI Project OS.

### Các phương án

- Không áp dụng.

### Phương án được chọn

Không áp dụng.

### Lý do

Tránh hiểu nhầm mẫu thành quyết định đã chốt.

### Hệ quả

- Các ADR thật bắt đầu từ `ADR-001`.

### Điều kiện xem xét lại

Không áp dụng.


## ADR-026 — Mô hình phase A–F (AI Project OS v2)

- ID: `ADR-026`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Mô hình Phase 0–10/0–11 tuyến tính khó định tuyến khi người dùng sửa một phần (số liệu vs câu chữ vs trích dẫn). Cần mô hình theo miền công việc, tái dùng cho mọi đề tài.

### Các phương án

- Giữ 0–11 và thêm lớp meta.
- Thay bằng 6 phase A–F theo miền: vấn đề, tài liệu, dữ liệu, viết, xuất bản SIM, dữ liệu thật.

### Phương án được chọn

Sáu phase A–F; ánh xạ chi tiết tại `docs/requirements/ban-do-phase-a-f.md`. Commit template: `[OS-T<n>]`; commit đề tài: `[<PHASE>-T<n>]` (ví dụ `[C-T2]`).

### Lý do

Mỗi phase gắn một miền sự thật rõ; agent không đoán phase; cổng ra từng phase đo được.

### Hệ quả

- `.ai/roadmap.md` dùng A–F.
- Phase F chỉ kích hoạt khi người dùng gửi dữ liệu thật.
- Đổi A làm `LOCK-VAR` → `STALE` (ADR-029).

### Điều kiện xem xét lại

Khi có loại công trình không khớp 6 miền (ví dụ chỉ bài báo không luận văn).


## ADR-027 — Registry agent + skill theo phase

- ID: `ADR-027`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Cần mỗi công việc chính có agent định danh với hợp đồng input/output và nguồn sự thật.

### Các phương án

- Chỉ Cursor Skills.
- Chỉ registry văn bản trong `.ai/`.
- Kết hợp: skill theo phase (tri thức + PLAN-FIRST) + registry `.ai/agents/` (hợp đồng).

### Phương án được chọn

Kết hợp. Skill lõi tại `*-skill/` + symlink `.agents/skills/` và `.cursor/skills/`. Hợp đồng tại `.ai/agents/<ma>.md` + `registry.md`.

### Lý do

Tiền lệ ADR-019/020; hợp đồng kiểm soát “chương lấy sự thật từ đâu”.

### Hệ quả

- Agent viết chương không được gõ số tay khi có `results.json`.
- Skill `dieu-phoi-phase` bắt buộc hỏi khi `active_phase` null.

### Điều kiện xem xét lại

Khi Cursor đổi cơ chế discovery skill.


## ADR-028 — `.ai/state.yaml` nguồn sự thật máy đọc

- ID: `ADR-028`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Trạng thái phase chỉ nằm trong Markdown khiến agent tự đoán.

### Phương án được chọn

File `.ai/state.yaml` (os_version, active_phase, phases, locks, manuscript_binding). `scripts/check_state.py` kiểm schema, depends_on, checksum; tự đặt `STALE` khi lệch. Build gọi check trước khi xuất bản.

### Lý do

Máy đọc được; `active_phase: null` = phải hỏi người dùng (ADR-031).

### Hệ quả

- Agent đọc `state.yaml` ngay sau `AGENTS.md`.
- `roadmap.md` vẫn là nhật ký người đọc; không thay thế state.yaml.

### Điều kiện xem xét lại

Khi cần đồng bộ multi-repo hoặc CI bắt buộc.


## ADR-029 — Khóa 3 tầng LOCK-VAR / LOCK-SIM / LOCK-REAL

- ID: `ADR-029`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

“Khóa” trước đây chỉ là quy ước; dictionary đổi mà CSV sim không đổi đã xảy ra trên đề tài mẫu.

### Phương án được chọn

Ba khóa trong `state.yaml`: `variables`, `sim`, `real` với status `OPEN|LOCKED|STALE`, version, source, sha256, depends_on. Lệnh `scripts/lock_data.py`. Build fail nếu khóa cần thiết `STALE` hoặc thiếu khi profile yêu cầu.

### Lý do

Phát hiện lệch cột/schema sớm; lan truyền STALE khi thượng nguồn đổi.

### Hệ quả

- Đổi A / dictionary → mở khóa lại C.
- Phase E yêu cầu `LOCK-SIM`; Phase F yêu cầu `LOCK-REAL`.

### Điều kiện xem xét lại

Khi thêm khóa hình / phụ lục số liệu riêng.


## ADR-030 — Dấu xuất xứ + token bảng kết quả

- ID: `ADR-030`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Copy-paste số liệu vào Markdown phá đồng nhất giữa phase; thiếu nhãn SIM/REAL trên mọi file.

### Phương án được chọn

1. HTML comment provenance ở đầu mọi `.md` bản thảo (`scripts/stamp_provenance.py --write|--check`).
2. Bundle `analysis/outputs/<data_version>/results.json` + bảng `.md`.
3. Token `{{TABLE:x}}` / `{{VALUE:key}}` inject bởi `scripts/inject_results.py` lúc build.

### Lý do

Pandoc bỏ qua HTML comment; Phase F chỉ đổi binding + chạy lại analyze.

### Hệ quả

- Gate provenance trong `build_pre_data.sh`.
- Cấm gõ số tay vào chương kết quả khi đã có bundle.

### Điều kiện xem xét lại

Khi chuyển sang include/transclusion native của Pandoc.


## ADR-031 — Không đoán phase đang thao tác

- ID: `ADR-031`
- Ngày: `2026-08-26`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Người dùng giao tiếp với repo mà không luôn nêu phase; agent tự suy diễn gây sửa sai miền.

### Phương án được chọn

Nếu `.ai/state.yaml` có `active_phase: null` hoặc yêu cầu chạm nhiều phase / không map một-một → **hỏi lại** người dùng trước khi sửa. Skill `dieu-phoi-phase` và `AGENTS.md` bắt buộc quy tắc này.

### Lý do

Giảm sửa nhầm; giữ đồng nhất dữ liệu giữa phase.

### Hệ quả

- Không tự đặt `active_phase` trừ khi người dùng xác nhận rõ.
- Định tuyến sửa: số liệu→C; câu chữ chương→D; trích dẫn→B; layout→E; mục tiêu/thiết kế→A; data thật→F.

### Điều kiện xem xét lại

Khi có UI chọn phase tường minh trong IDE.


## ADR-032 — Bố cục mặc định đề tài cơ sở

- ID: `ADR-032`
- Ngày: `2026-12-15`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Template hay dùng cho đề tài cơ sở. Người dùng xác nhận không cần phụ bìa, lời cảm ơn, lời cam đoan; muốn khớp trình tự luận văn mẫu (bỏ các phần đó): danh mục viết tắt trước mục lục; Kết luận và Khuyến nghị là hai heading riêng; mục lục có Tài liệu tham khảo và Phụ lục.

### Các phương án

- Giữ thứ tự BSNT đầy đủ (phụ bìa + cảm ơn + cam đoan + Chương 5 KL/KN).
- Chỉ bỏ cảm ơn/cam đoan, giữ phụ bìa và Chương 5.
- Khớp trình tự mẫu đề tài cơ sở: bỏ phụ bìa / cảm ơn / cam đoan; viết tắt trước mục lục; KL + Khuyến nghị tách; mục lục có TLTK + Phụ lục.

### Phương án được chọn

Phương án thứ ba. ADR-003 (thích ứng BSNT / Đông Anh về cơ quan, font, lề) giữ nguyên như lịch sử; ADR này ghi **mặc định ghép** của template đề tài cơ sở.

### Lý do

Đúng xác nhận người dùng; giảm trang front matter không dùng; khớp bố cục thực tế các đề tài cơ sở đã nộp.

### Hệ quả

- `scripts/build_pre_data.sh`: FRONT = bìa + danh mục viết tắt; danh mục bảng/hình/biểu đồ sau mục lục.
- Không stub / không ghép `phu-bia.md`, `loi-cam-on.md`, `loi-cam-doan.md`.
- `06-ket-luan-kien-nghi.md`: `# KẾT LUẬN` và `# KHUYẾN NGHỊ`.
- Mục lục gắn thêm TLTK + Phụ lục; không điền số trang in cho hai dòng đó.
- `cover.end_marker` = `DANH MỤC CHỮ VIẾT TẮT`.
- Skill bố cục v1.3 + checklist/catalog lỗi cập nhật theo quy ước này.

### Điều kiện xem xét lại

Khi đơn vị đào tạo bắt buộc phụ bìa / cảm ơn / cam đoan / đánh số Chương 5 cho KL–KN.


## ADR-033 — KTC 95% một tỷ lệ hoặc một trung vị, không so sánh tầng

- ID: `ADR-033`
- Ngày: `2026-12-31`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Protocol đã khóa một nhóm mô tả, không kiểm định so sánh, không p-value. Chủ nhiệm xác nhận `add_ci`: được thêm khoảng tin cậy 95% cho một tỷ lệ hoặc một trung vị khi vẫn không dùng để so sánh tầng. Không mở Phase A.

### Các phương án

- Giữ C-T6: mô tả, không KTC.
- Thêm KTC 95% một tỷ lệ / một trung vị, cấm so sánh tầng.
- Mở kiểm định, hồi quy hoặc Kaplan–Meier.

### Phương án được chọn

Phương án thứ hai. KTC 95% một tỷ lệ dùng Wilson, phù hợp n nhỏ; ghi tên phương pháp ở chú thích. KTC 95% một trung vị dùng khoảng nhị thức theo thống kê thứ tự. Không gắn KTC để so sánh tầng. Không p-value, không hồi quy, không Kaplan–Meier.

### Lý do

Đúng xác nhận chủ nhiệm; giữ thiết kế một nhóm; KTC một ước lượng không phải kiểm định so sánh.

### Hệ quả

- Bảng toàn nhóm được gắn KTC 95% khi ước lượng một tỷ lệ hoặc một trung vị.
- Bảng cắt tầng giữ đếm mô tả, chú thích không so sánh, không cột KTC so sánh.
- `scripts/check_results_tables.py` cấm p-value và cấm KTC so sánh tầng; cho phép KTC đã xác nhận.
- Không sửa protocol Phase A, dictionary, hay CSV.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi kế hoạch thống kê ở Phase A và chấp nhận STALE khóa C.


## ADR-034 — Đo sỏi CT: đường kính lớn nhất là biến phân tích chính

- ID: `ADR-034`
- Ngày: `2026-12-31`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm xác nhận quy tắc đo sỏi, yêu cầu mở khóa biến và SIM rồi khóa lại. CSV `sim-v1.0` chỉ có một số `co_soi_luc_chon_mm`, không có mô tả A × B.

### Phương án được chọn

- Ghi kích thước CT nguyên bản, chiều dài mm, chiều rộng mm, đường kính lớn nhất mm.
- A × B: dài = số lớn hơn; rộng = số nhỏ hơn; đường kính lớn nhất = số lớn hơn.
- Một kích thước: đường kính lớn nhất = số đó; chiều còn lại trống; không suy diễn.
- Không trung bình hai kích thước; không bịa khi thiếu; không rõ thì cần xác minh.
- Đường kính lớn nhất là biến phân tích chính. `co_soi_luc_chon_mm` giữ làm ánh xạ phân tích từ đường kính lớn nhất.
- SIM hiện tại: nguyên bản và đường kính lớn nhất lấy từ giá trị hiện có; dài và rộng để trống.

### Hệ quả

- LOCK-VAR `var-v1.1`, LOCK-SIM `sim-v1.1` dẫn xuất từ `sim-v1.0`.
- Phân tích bảng dùng đường kính lớn nhất.
- Không bịa cặp kích thước trên SIM.

### Điều kiện xem xét lại

Khi có dữ liệu thật với mô tả CT A × B hoặc một kích thước, áp dụng cùng quy tắc; không đổi quy tắc im lặng.


## ADR-035 — Sỏi đã ra chỉ khi CT tiết niệu không cản quang xác nhận

- ID: `ADR-035`
- Ngày: `2026-12-31`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Đề cương cũ gắn sỏi đã ra với CT sau 1 tháng. Dictionary C-T2 cho ghi đã ra theo ngày người bệnh báo hoặc ngày khám, không bắt buộc CT. Chủ nhiệm đã chốt định nghĩa và cho áp dụng.

### Phương án được chọn

- Chỉ công nhận sỏi đã ra khi CT tiết niệu không cản quang không còn sỏi niệu quản.
- Người báo sỏi ra trước 1 tháng: chụp CT ngay khi báo.
- Người chưa báo ra: CT ở mốc 1 tháng.
- Kết cục phụ số ngày tống sỏi lấy ngày CT xác nhận, không lấy ngày báo.
- Ngày báo vẫn ghi để dừng thuốc, không thay CT.
- Người báo ra nhưng không có CT: không ghi đã ra. Không bịa CT.
- Đơn vị phân tích: người bệnh. Biến cỡ chính: đường kính lớn nhất. Quy tắc A × B giữ nguyên.
- Thêm biến `ngay_bao_soi_ra` để tách ngày báo khỏi ngày CT. Giữ tên cột CT cũ; đổi nhãn thành CT kết cục.

### Hệ quả

- LOCK-VAR `var-v1.2`, LOCK-SIM `sim-v1.3`. Giữ `sim-v1.0`, `sim-v1.1`, `sim-v1.2`.
- Dòng SIM đã ra phải có CT xác nhận.
- Không đóng phase C. Không mở Phase D/E. Không viết chương.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi lịch CT hoặc định nghĩa sỏi đã ra; không đổi im lặng.

## ADR-036 — Tiêu đề và trình bày bộ gọn LV-1 đến LV-7

- ID: `ADR-036`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Kiểm toán LV-1 đến LV-7 trên `sim-v1.3` không thấy lệch số. Chủ nhiệm duyệt tiêu đề đề xuất và sửa 12 lỗi trình bày bắt buộc B1–B12.

### Phương án được chọn

- Áp caption LV đã duyệt; giữ mã `Bảng LV-n` trên bản xem thử.
- Sửa chú thích, cột, đơn vị mm, dấu trừ typographic trên LV-6, n/N hàng đếm LV-7.
- Giữ nguyên số. Không đổi định nghĩa CT. Không đổi CSV hay dictionary.
- Giữ hai KTC trung vị trên LV-1; chú thích khớp hai hàng đó.
- Giữ một bảng LV-5; tách cột n người bệnh đã ra và cột số đã ra tích lũy.

### Hệ quả

- Bundle `sim-v1.3` và bộ xem thử cập nhật phần trình bày LV.
- Không đóng phase C. Không mở Phase D/E. Không viết chương.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi tiêu đề, đánh số chương, hoặc chọn tách bảng LV.

## ADR-037 — Tiêu đề rút gọn bộ gọn LV-1 đến LV-7

- ID: `ADR-037`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chưa duyệt bộ tiêu đề dài của ADR-036 và bộ tiêu đề quá ngắn. Chủ nhiệm đã duyệt bảy tiêu đề rút gọn cho bộ xem thử LV-1 đến LV-7 trên `sim-v1.3`.

### Phương án được chọn

- Áp đúng bảy tiêu đề rút gọn đã duyệt; giữ mã `Bảng LV-n` trên bản xem thử.
- Giữ nguyên số. Không đổi CSV, dictionary hay khóa.
- Bên sỏi, creatinin và số lần đặt Voltaren đã được chủ nhiệm chốt về định nghĩa, nhưng chưa có cột trên `sim-v1.3`. Không điền số.
- Việc còn lại sau khi được phép: mở khóa, thêm định nghĩa, sinh SIM mới có nhãn, khóa lại.

### Hệ quả

- Bundle `sim-v1.3` và bộ xem thử dùng caption rút gọn đã duyệt.
- Không đóng phase C. Không mở Phase D/E. Không viết chương.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi tiêu đề, đánh số chương, hoặc cho mở khóa để thêm ba nhóm biến.

## ADR-038 — Bên sỏi, creatinin và số lần đặt Voltaren trên SIM mới

- ID: `ADR-038`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn sinh lại dữ liệu mô phỏng và thêm ba nhóm biến vào bảng LV. Phase C chưa đóng.

### Phương án được chọn

- Bên sỏi chỉ trái hoặc phải trên CT lúc chọn. Không nhận sỏi hai bên vì chỉ định ngoại khoa. Đưa vào LV-1.
- Creatinin µmol/L lúc chọn vào LV-1. Creatinin ngày CT kết cục trình bày cùng LV-7. Không đặt ngưỡng suy thận.
- Voltaren 100 mg đặt hậu môn, tối đa 2 lần mỗi ngày. Cần lần thứ 3 trong ngày thì chuyển ngoại khoa. Đếm số lần đặt khi không quá 2 lần mỗi ngày, từ ngày bắt đầu tamsulosin đến ngày CT kết cục, hoặc ngày dừng thuốc nếu chuyển ngoại khoa. Khoảng đếm gồm cả ngày bắt đầu và ngày kết thúc. Đưa vào LV-3.
- Giữ `dung_giam_dau_khi_dau`, khớp với số lần đặt lớn hơn 0.
- Giữ `sim-v1.3`. Khóa `var-v1.3` và `sim-v1.4`. Giữ bảy tiêu đề đã duyệt.

### Hệ quả

- Bundle `sim-v1.4` và bộ xem thử dùng số SIM mới, nhãn SIM.
- Không đóng phase C. Không mở Phase D/E. Không viết chương.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi định nghĩa ba nhóm biến, đặt ngưỡng creatinin, hoặc đóng phase C.

## ADR-039 — Chuẩn hóa thuật ngữ đào thải sỏi và bộ khóa C-T16

- ID: `ADR-039`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chốt triển khai kế hoạch làm lại biến số và bộ bảng kết quả gọn. Cần thống nhất thuật ngữ, giữ bảng kiểm toán nội bộ, và sinh vòng khóa mới mà không ghi đè bản lịch sử.

### Phương án được chọn

- Chuẩn hóa từ "tống sỏi" sang "đào thải sỏi" trên bộ bảng kết quả gọn, chú thích và câu trình bày.
- Đổi tên biến kỹ thuật `dung_thuoc_ho_tro_tong_soi_khac` thành `dung_thuoc_ho_tro_dao_thai_soi_khac`.
- Giữ cả hai biến dùng giảm đau: biến nhị phân có/không dùng giảm đau và biến số lần đặt Voltaren.
- Bỏ hàng tiêu chuẩn chọn/loại khỏi LV-3 trong bộ gọn; giữ các hàng này ở bảng kiểm toán nội bộ.
- Giữ bốn hình trong bộ xem thử, tất cả gắn nhãn SIM.
- Mở khóa và khóa lại thành `LOCK-VAR var-v1.4`, `LOCK-SIM sim-v1.5`; giữ `var-v1.3` và `sim-v1.4`.

### Hệ quả

- Bundle mới tại `analysis/outputs/sim-v1.5/` và bộ xem thử cập nhật theo thuật ngữ mới.
- Không mở Phase D/E. Không dùng dữ liệu thật. Không p-value.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi thuật ngữ, đổi danh mục bảng gọn, hoặc thay quy tắc Voltaren/CT xác nhận.

## ADR-040 — Tách LV-1 và thêm so sánh tỷ lệ đào thải theo nhóm trên SIM

- ID: `ADR-040`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm yêu cầu tách riêng bảng đặc điểm người bệnh và bảng đặc điểm sỏi, bổ sung biến đoạn sỏi lúc chọn, và thêm bảng so sánh tỷ lệ đào thải theo nhóm khi trình bày bản SIM.

### Phương án được chọn

- Tách LV-1 thành hai bảng: đặc điểm người bệnh và đặc điểm sỏi.
- Thêm biến `doan_soi_luc_chon` với hai mức `doan_chau` và `doan_sat_bang_quang`.
- Sinh khóa mới `var-v1.5` / `sim-v1.6`, giữ lịch sử `sim-v1.5`.
- Thêm một bảng so sánh tỷ lệ đào thải theo giới, đoạn sỏi lúc chọn, và tầng đường kính lớn nhất; báo giá trị p tham khảo trên dữ liệu SIM, ghi rõ kiểm định dùng và giới hạn cỡ mẫu nhỏ.

### Hệ quả

- Bộ xem thử LV có thêm bảng so sánh theo nhóm nhưng vẫn gắn nhãn SIM và cảnh báo không kết luận nghiên cứu thật.
- Phase C tiếp tục mở; không mở D/E.

### Điều kiện xem xét lại

Khi chủ nhiệm đổi danh mục bảng hoặc quyết định bỏ/đổi bảng so sánh theo nhóm.

## ADR-041 — Mở lại Phase A để so sánh chủ đề

- ID: `ADR-041`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm đồng ý mở lại Phase A và bắt đầu bằng việc so sánh các chủ đề khả thi tại Bệnh viện Đa khoa Đông Anh. Mốc cũ vẫn còn: Phase A từng đóng ngày 2026-12-31 tại A-T6; Phase B từng đóng tại B-T7; Phase C đang `DOING` tại C-T20; khóa `var-v1.5` và `sim-v1.6` đang `LOCKED`. Chủ đề, kết cục và tên cũ không được coi là mặc định của vòng làm lại.

### Phương án được chọn

- Đặt `active_phase` thành `A` và Phase A thành `DOING`.
- Giữ ngày cổng cũ trong nhật ký và ADR này. `gate_passed` của Phase A trên state để `null` vì cổng đang mở lại.
- Giữ Phase B `DONE` và Phase C `DOING`. Không mở D/E/F.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì nội dung protocol Phase A chưa đổi.
- Chưa mở khóa C. Bản đồ phase ghi đổi mục tiêu kéo theo mở khóa C; việc đó chỉ làm khi nội dung Phase A thật sự đổi và có lệnh.
- Không chốt chủ đề trong ADR này.

### Lý do

ADR-031 cho phép ghi phase khi người dùng đã xác nhận. Chủ nhiệm đã đồng ý mở lại Phase A. Bản đồ phase mục 5 chỉ đánh STALE khi đổi nội dung Phase A đã `DONE`. Lượt này chưa sửa protocol, dictionary, SIM hay bảng.

### Hệ quả

- Task hiện tại là A-T7.
- Bước tiếp theo là chủ nhiệm chọn một chủ đề từ danh sách so sánh.
- Khi chủ đề được chọn và file Phase A bị sửa, phải đánh `STALE` khóa biến trước khi sửa hạ nguồn.

### Điều kiện xem xét lại

Khi chủ nhiệm chọn chủ đề, hoặc yêu cầu đánh STALE và mở khóa C.

## ADR-042 — Chọn chủ đề sỏi niệu quản và điều trị nội khoa hỗ trợ đào thải

- ID: `ADR-042`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Sau danh sách so sánh chủ đề, chủ nhiệm chọn phương án 1: sỏi niệu quản và điều trị nội khoa hỗ trợ đào thải. Chưa chốt tên. Chưa chốt kết cục. Kết cục cũ không phải mặc định.

### Phương án được chọn

- Ghi chủ đề đã chọn vào trạng thái quản lý.
- Giữ tên chính thức cũ là mốc, chưa chốt tên mới.
- Lập phương án kết cục để chủ nhiệm chọn.
- Không sửa file protocol, dictionary, SIM, bảng.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Bước chọn chủ đề đã có quyết định của chủ nhiệm. Bước kết cục chưa đóng. Bản đồ phase chỉ đánh STALE khi đổi nội dung Phase A. Lượt này chưa sửa file protocol.

### Hệ quả

- Task hiện tại là A-T8.
- Việc tiếp theo là chủ nhiệm chọn tiến cứu hay hồi cứu, rồi chốt kết cục chính và phụ.

### Điều kiện xem xét lại

Khi chủ nhiệm chốt kết cục, hoặc yêu cầu sửa file protocol.

## ADR-043 — Chốt một phần thiết kế và kết cục chính KC-1

- ID: `ADR-043`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chốt một phần bước kết cục. Tên đề tài chưa chốt. Protocol chưa được sửa thành bản khóa.

### Phương án được chọn

- Thiết kế: tiến cứu kết hợp hồi cứu.
- Hồi cứu chỉ lấy người bệnh dùng thuốc đúng phác đồ và có CT hệ tiết niệu xác nhận hết sỏi trong 1 tháng dùng thuốc.
- Kết cục chính: KC-1, hết sỏi trên phim tại một mốc cố định.
- Chưa chốt loại phim phần tiến cứu, mẫu số người không có phim hoặc mất theo dõi, và kết cục phụ.
- Không sửa file protocol, dictionary, SIM, bảng.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chỉ ghi phần đã có quyết định. Các điểm còn mở thì chưa khóa protocol.

### Hệ quả

- Task hiện tại là A-T9.
- Bước kết cục chưa đóng.

### Điều kiện xem xét lại

Khi chủ nhiệm chốt các điểm còn mở, hoặc yêu cầu sửa file protocol.

## ADR-044 — Chốt kết cục đủ để đề xuất tên

- ID: `ADR-044`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chốt thêm phần còn lại của bước kết cục. Tên chưa chốt. Protocol chưa khóa.

### Phương án được chọn

- Tiến cứu cũng chỉ xác nhận bằng CT hệ tiết niệu trong 1 tháng.
- Người không có phim hoặc mất theo dõi giữ trong mẫu số, ghi chưa xác nhận hết sỏi.
- Kết cục phụ: KP-1, KP-2, KP-3, KP-5. Không chọn KP-4.
- Bước kết cục đủ để đề xuất tên. Chưa chốt tên.
- Không sửa protocol, dictionary, SIM, bảng. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã chốt các điểm kết cục được yêu cầu ở bước 2. Tên là bước sau và phải do chủ nhiệm chọn.

### Hệ quả

- Task hiện tại là A-T10.
- Có thể đề xuất tên. Không được ghi tên đề xuất thành tên chính thức.

### Điều kiện xem xét lại

Khi chủ nhiệm chọn tên, hoặc yêu cầu khóa protocol.

## ADR-045 — Chốt tên, phạm vi đoạn xa và đánh giá an toàn

- ID: `ADR-045`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chốt tên đề tài và khóa thêm phạm vi. Phác đồ thuốc vòng mới chưa khóa. Protocol chưa sửa.

### Phương án được chọn

- Tên chính thức: Đánh giá tính an toàn và hiệu quả điều trị nội khoa đào thải sỏi niệu quản đoạn xa tại Bệnh viện đa khoa Đông Anh.
- Phạm vi: sỏi niệu quản đoạn xa; có đánh giá tính an toàn.
- KP-5 vẫn là kết cục phụ đã chọn. Ngưỡng chi tiết an toàn chưa chốt: `TODO: Cần người dùng cung cấp`. Không tự đặt ngưỡng.
- Bắt đầu tìm tài liệu vòng mới. Không dùng tên thuốc cũ làm phác đồ đã khóa.
- Không xây biến số, không lập dàn ý, không sửa protocol, dictionary, SIM, bảng, `library.bib`.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`. Chưa mở lại Phase B.

### Lý do

Chủ nhiệm đã chốt tên và hai điểm phạm vi. Tìm tài liệu là bước 4 của vòng làm lại. Sửa BibTeX thuộc Phase B, chưa được lệnh mở lại.

### Hệ quả

- Task hiện tại là A-T11.
- Tên cũ chỉ còn là mốc lịch sử.

### Điều kiện xem xét lại

Khi chủ nhiệm khóa phác đồ, chốt ngưỡng an toàn, hoặc yêu cầu sửa protocol hay mở lại Phase B.

## ADR-046 — Nhận 15 nguồn và mở kế hoạch biến số vòng mới

- ID: `ADR-046`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chấp nhận 15 nguồn đã xác minh. Bước 5 là xây biến số, kế hoạch phân tích và cách trình bày. Dictionary cũ vẫn khóa.

### Phương án được chọn

- Dùng 15 nguồn đã xác minh. Không dùng 8 nguồn chưa xác minh.
- Khi nêu tài liệu Việt Nam, ghi đủ họ và tên.
- Lập kế hoạch trên store. Không lấy bộ biến hay bảng cũ làm mặc định.
- Phác đồ thuốc và ngưỡng KP-5 ghi `TODO: Cần người dùng cung cấp`.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm yêu cầu bắt đầu bước 5 nhưng chưa cho sửa dictionary. Kế hoạch phải chờ duyệt trước khi khóa biến.

### Hệ quả

- Task hiện tại là A-T12.
- Bộ biến cũ chỉ còn là mốc lịch sử cho đến khi chủ nhiệm duyệt bộ mới.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, khóa phác đồ, chốt ngưỡng KP-5, hoặc yêu cầu sửa dictionary.

## ADR-047 — Ghi lời đo lường còn mở, chưa đóng bước biến

- ID: `ADR-047`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời các mục đo lường còn mở. Một số phần chưa nói. Lời mới lệch với kết cục đã khóa ở ba điểm.

### Phương án được chọn

- Ghi nguyên văn ý sáu mục chủ nhiệm nói vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Bỏ TODO chỉ ở phần đã nói.
- Giữ `TODO: Cần người dùng cung cấp` cho thời gian dùng thuốc, ngưỡng vận hành dừng điều trị, tên thuốc giảm đau, liều, và cách ghi giảm đau ở phần tiến cứu.
- Ghi ba điểm lệch thành điểm còn mở. Không tự chọn một phía.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Không được biến phần chưa nói thành quy định, và không được hòa giải im lặng lời mới với kết cục đã khóa.

### Hệ quả

- Task hiện tại là A-T13.
- Bước biến vẫn chờ chủ nhiệm duyệt và hòa giải điểm lệch.

### Điều kiện xem xét lại

Khi chủ nhiệm nêu phần còn TODO, hòa giải điểm lệch, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-048 — Ghi câu còn mở, đề xuất creatinin chưa khóa

- ID: `ADR-048`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời các câu còn mở về thời gian dùng thuốc, ngưỡng dừng điều trị, mẫu hồi cứu, ngày tiểu ra sỏi và thuốc giảm đau. Chủ nhiệm yêu cầu đề xuất mức creatinin cho suy thận cấp.

### Phương án được chọn

- Ghi nguyên văn ý vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Ngày tiểu ra sỏi không xác nhận hết sỏi, chỉ CT.
- Hồi cứu không có CT thì loại khỏi nghiên cứu. Không áp quy tắc này sang tiến cứu.
- Nếu kết cục đã khóa còn giữ người không có phim trong mẫu số, ghi điểm còn mở. Không tự chọn.
- Ghi đúng chữ voltarel.
- Ghi cả “quá 5 lần” và “tối đa 5 lần đặt”. Không tự hòa.
- Đề xuất định nghĩa creatinin KDIGO 2012 đã xác minh. Để ĐỀ XUẤT, chưa khóa, không ghi vào cách đo như đã khóa.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Không được biến đề xuất thành ngưỡng đã chốt, và không được hòa giải im lặng lời mới với kết cục đã khóa.

### Hệ quả

- Task hiện tại là A-T14.
- Bước biến vẫn chờ chủ nhiệm duyệt.

### Điều kiện xem xét lại

Khi chủ nhiệm chốt creatinin, hòa điểm còn mở, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-049 — Chấp nhận creatinin KDIGO và tách quy tắc CT hai nhánh

- ID: `ADR-049`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chốt creatinin theo KDIGO và chốt quy tắc người không có CT khác nhau giữa tiến cứu và hồi cứu.

### Phương án được chọn

- Ghi chấp nhận KDIGO vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Đơn vị ghi µmol/l. Không thêm tiêu chí lượng nước tiểu.
- Mức nền lấy lúc nào giữ `TODO: Cần người dùng cung cấp`.
- Nguồn KDIGO ghi trong hồ sơ biến. Không đưa vào `library.bib`.
- Tiến cứu: người không có CT sau 1 tháng giữ trong mẫu số, ghi chưa xác nhận hết sỏi.
- Hồi cứu: không có CT thì loại khỏi nghiên cứu.
- Không áp quy tắc loại của hồi cứu sang tiến cứu.
- Giữ TODO bằng chứng NKTN, thang độ thận giãn, và TODO đo lường khác chưa hỏi.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã chọn hai điểm này. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T15.
- Bước biến vẫn chờ chủ nhiệm duyệt.

### Điều kiện xem xét lại

Khi chủ nhiệm nêu TODO còn lại, duyệt kế hoạch, yêu cầu đưa KDIGO vào tài liệu tham khảo, hoặc yêu cầu sửa dictionary.

## ADR-050 — Loại cả hai nhánh khi không có CT; đề xuất chưa khóa

- ID: `ADR-050`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm đổi quy tắc CT và yêu cầu đề xuất về NKTN, thang thận giãn và cách ghi creatinin.

### Phương án được chọn

- Ghi nguyên văn ý vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Cả hồi cứu và tiến cứu không có CT thì loại khỏi nghiên cứu.
- Quyết định này thay lời giữ người tiến cứu không có CT trong mẫu số.
- Ngày đái ra sỏi vẫn không xác nhận hết sỏi.
- Đái ra sỏi là biến phân tích thêm, không dùng để đánh giá kết cục.
- NKTN, thang thận giãn và cách ghi creatinin chỉ ghi ĐỀ XUẤT, chưa khóa.
- Không tự chọn một ngưỡng CFU khi nguồn đã mở không cùng ngưỡng.
- Không tự đổi “độ 2” sang một mức của thang đề xuất.
- Chưa loại tiêu chí creatinin.
- Không đưa nguồn đề xuất vào `library.bib`.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã đổi quy tắc CT. Phần đề xuất chưa được chấp nhận thì không được ghi như đã khóa.

### Hệ quả

- Task hiện tại là A-T16.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Quy tắc CT khác nhau của hai nhánh trong ADR-049 không còn hiệu lực cho vòng này. Chấp nhận creatinin KDIGO trong ADR-049 vẫn giữ.

### Điều kiện xem xét lại

Khi chủ nhiệm chấp nhận hay sửa đề xuất, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-051 — Chấp nhận NKTN, thang SFU và cách ghi creatinin

- ID: `ADR-051`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chấp nhận ba đề xuất về NKTN, thang thận giãn và cách ghi creatinin.

### Phương án được chọn

- Ghi đúng lựa chọn đã hiện vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- NKTN: cấy khuẩn nước tiểu kết luận dương tính; ghi số khuẩn lạc nếu có; không khóa một ngưỡng CFU. Sốt hoặc rét run ghi riêng. Không có kết quả cấy thì không ghi bằng chứng NKTN.
- Thận giãn: thang SFU độ 0 đến 4; dừng điều trị khi độ 2 trở lên. Đánh giá bằng siêu âm hoặc CT. Độ 2: giãn bể thận và đài, chưa teo nhu mô. Không đổi sang thang Leo.
- Cách đọc độ SFU trên CT còn mở. Không tự đặt.
- Creatinin: giữ tiêu chí. Mức nền là số gần nhất trước hoặc đúng ngày bắt đầu điều trị, nếu hồ sơ có. Nội trú, ngoại trú và hồi cứu chỉ dùng số đã có. Thiếu số thì ghi thiếu, không ghi là thận không xấu đi. Không bỏ tiêu chí creatinin.
- Không đưa nguồn đề xuất vào `library.bib`.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã chọn ba điểm đã hiện. Phần chưa nói, gồm cách đọc độ SFU trên CT, không được tự điền.

### Hệ quả

- Task hiện tại là A-T17.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Các ĐỀ XUẤT trong ADR-050 về ba điểm này đã được thay bằng lựa chọn đã chấp nhận. Quy tắc CT hai nhánh trong ADR-050 vẫn giữ.

### Điều kiện xem xét lại

Khi chủ nhiệm nêu cách đọc độ SFU trên CT, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-052 — Ghi lời yêu cầu đề xuất cách đọc độ SFU; đề xuất chưa khóa

- ID: `ADR-052`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu đọc độ SFU bằng lời yêu cầu đề xuất. Đây chưa phải chấp nhận một cách đọc đã khóa.

### Phương án được chọn

- Ghi nguyên văn: Đề xuất cho tôi: nếu siêu âm hoặc CT có bằng chứng kết luận thận giãn độ 2 thì dừng.
- Ghi ĐỀ XUẤT đọc độ SFU vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`, chưa khóa.
- Tách lời chủ nhiệm với đề xuất thêm.
- Không bịa nguồn mới.
- Không đưa nguồn đề xuất vào `library.bib`.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm yêu cầu đề xuất. Đề xuất chưa được chấp nhận thì không được ghi như đã khóa.

### Hệ quả

- Task hiện tại là A-T18.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Thang SFU và ngưỡng dừng độ 2 trở lên trong ADR-051 vẫn giữ. Cách đọc độ chưa khóa.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt hay sửa ĐỀ XUẤT đọc độ SFU, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-053 — Chấp nhận cách đọc độ thận giãn

- ID: `ADR-053`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chấp nhận đề xuất đọc độ thận giãn đã ghi ở A-T18.

### Phương án được chọn

- Ghi bốn điểm là đã chốt vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Dừng điều trị khi báo cáo siêu âm hoặc báo cáo CT kết luận thận giãn độ SFU 2 trở lên.
- Chỉ lấy kết luận đã ghi trên báo cáo. Không suy độ nếu báo cáo chỉ ghi thận giãn mà không ghi độ.
- Một trong hai phương tiện kết luận độ 2 trở lên thì dừng, dù phương tiện kia không kết luận như vậy.
- Báo cáo không ghi độ: ghi thiếu độ, không ghi là không phải dừng vì thận giãn.
- Không đưa nguồn đề xuất vào `library.bib`.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã chấp nhận đề xuất. Phần chưa nói vẫn không được tự điền.

### Hệ quả

- Task hiện tại là A-T19.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- ĐỀ XUẤT đọc độ trong ADR-052 đã được thay bằng quyết định đã chốt.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch biến số và bảng, hoặc yêu cầu sửa dictionary.

## ADR-054 — Ghi mốc 1 tháng, CT không cản quang và loại sỏi hai bên

- ID: `ADR-054`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời ba mục đo lường còn mở.

### Phương án được chọn

- Ghi nguyên văn ý vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- 1 tháng tính từ thời điểm NB khám được cho dùng thuốc.
- CT: đều dùng CT hệ tiết niệu thường quy không tiêm thuốc cản quang.
- Sỏi hai bên loại khỏi nghiên cứu.
- Không đổi “1 tháng” thành 30 ngày hay một tháng lịch.
- Giữ lời “tối đa 4 tuần (30 viên)”. Nếu hai lời còn khác mốc, ghi còn mở, không tự hòa.
- Không áp “không tiêm thuốc cản quang” sang siêu âm.
- Giữ TODO can thiệp khi mới có chỉ định chưa làm thủ thuật.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã trả lời ba mục. Phần chưa nói không được tự điền, và hai mốc chưa được hòa thì không được tự chọn.

### Hệ quả

- Task hiện tại là A-T20.
- Bước biến vẫn chờ chủ nhiệm duyệt.

### Điều kiện xem xét lại

Khi chủ nhiệm hòa mốc thời gian, nêu can thiệp khi mới có chỉ định, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-055 — Ghi tuyển chọn khi không muốn mổ và mốc 30 viên

- ID: `ADR-055`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời hai điểm còn mở về tuyển chọn và mốc theo dõi.

### Phương án được chọn

- Ghi nguyên văn ý vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Giữ chữ “đồng ya” đúng như đã viết.
- Người có chỉ định ngoại khoa nhưng không muốn mổ, chấp nhận nguy cơ và đồng ý tham gia: vẫn tuyển vào nghiên cứu.
- Không đổi tiêu chuẩn loại sỏi hai bên.
- Mốc theo dõi lấy 30 viên. Hết thuốc thì khám lại, chụp CT để xác định.
- Không đổi mốc 30 viên thành 30 ngày hay một tháng lịch.
- Không xóa lời cũ về 1 tháng. Phần còn khác chữ ghi còn mở, không tự hòa quá lời.
- Giữ TODO tính can thiệp khi chỉ có chỉ định. Không suy từ lời tuyển chọn.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã trả lời hai điểm. Phần chưa nói và phần còn khác chữ không được tự điền hoặc tự hòa.

### Hệ quả

- Task hiện tại là A-T21.
- Bước biến vẫn chờ chủ nhiệm duyệt.

### Điều kiện xem xét lại

Khi chủ nhiệm hòa phần còn khác chữ, nêu cách đếm can thiệp khi chỉ có chỉ định, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-056 — Chỉ định chưa làm thủ thuật không tính là đã can thiệp

- ID: `ADR-056`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu can thiệp sau khi đã ghi tuyển chọn khi không muốn mổ.

### Phương án được chọn

- Ghi nguyên văn vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`: Đương nhiên không tính vì NB chưa được can thiệp ngoại khoa.
- Chỉ định lấy sỏi mà chưa làm thủ thuật thì không tính vào kết cục cần can thiệp.
- Chỉ tính khi đã được can thiệp ngoại khoa.
- Người có chỉ định nhưng không muốn mổ vẫn có thể được tuyển theo lời trước đó.
- Tuyển vào nghiên cứu khác với tính là đã can thiệp.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã trả lời câu can thiệp. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T22.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điều kiện xem xét lại của ADR-055 về cách đếm can thiệp đã được chủ nhiệm trả lời.

### Điều kiện xem xét lại

Khi chủ nhiệm hòa phần còn khác chữ, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-057 — Xác nhận mốc hết sỏi theo CT sau 30 viên

- ID: `ADR-057`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời “Đúng” cho câu về mốc xác nhận hết sỏi.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời “Đúng” vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Câu đã hỏi: hết sỏi được xác nhận bằng CT sau khi hết 30 viên, và chữ “1 tháng” chỉ còn là cách gọi của mốc đó.
- Áp vào điểm f: mốc xác nhận hết sỏi là CT sau khi hết 30 viên.
- Chữ “1 tháng”, “sau 1 tháng dùng thuốc”, và “1 tháng tính từ thời điểm NB khám được cho dùng thuốc” được hiểu là cách gọi của mốc 30 viên đó.
- Giữ nguyên văn các lời cũ. Không xóa kết cục đã khóa.
- Cách đo mốc đã được chủ nhiệm xác nhận theo 30 viên.
- Không đổi “1 tháng” thành 30 ngày hay một tháng lịch.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã xác nhận câu hỏi. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T23.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm f không còn mở.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-058 — Hồi cứu chỉ nhận người dùng đúng phác đồ tamsulosin 0,4 mg

- ID: `ADR-058`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu về lời hồi cứu “thuốc có tamsulosin” và phác đồ đã chốt.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Câu đã hỏi: lời hồi cứu đầu nói “thuốc có tamsulosin”, trong khi phác đồ đã chốt là tamsulosin 0,4 mg, uống 1 viên mỗi ngày, buổi sáng. Hồi cứu chỉ nhận người dùng đúng phác đồ đó phải không?
- Chủ nhiệm trả lời: “Đúng: hồi cứu chỉ nhận người có dùng thuốc đó.”
- Áp điểm c: hồi cứu chỉ nhận người dùng đúng phác đồ tamsulosin 0,4 mg, uống 1 viên mỗi ngày, buổi sáng.
- Giữ nguyên văn lời cũ “thuốc có tamsulosin”.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã xác nhận câu hỏi. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T24.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm c không còn mở.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-059 — Ghi tuổi từ 18, sỏi dưới 10 mm; danh mục can thiệp chỉ đề xuất

- ID: `ADR-059`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với hai lời tuổi và cỡ sỏi; danh mục can thiệp `ĐỀ_XUẤT`

### Bối cảnh

Chủ nhiệm trả lời ba mục về tuổi, cỡ sỏi và danh mục can thiệp.

### Phương án được chọn

- Ghi nguyên văn ý vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Tuổi: chỉ tính >= 18 tuổi. Không đổi thành “trên 18”. Không tự chọn ngày tính tuổi.
- Sỏi: kích thước dưới 10 mm. Cách đo vẫn là kích thước lớn nhất trên CT. Không đổi “dưới 10 mm” thành “≤ 10 mm”. Đơn vị ghi mm theo chữ đã viết.
- Danh mục can thiệp chỉ ghi ĐỀ XUẤT, chưa khóa: nội soi niệu quản lấy hoặc tán sỏi; tán sỏi ngoài cơ thể; lấy sỏi niệu quản qua da; phẫu thuật lấy sỏi niệu quản bằng mổ mở hoặc nội soi ổ bụng.
- Danh mục chỉ gồm can thiệp đã làm. Chỉ định chưa làm thủ thuật không tính là đã can thiệp.
- Nguồn đề xuất lấy từ 15 nguồn đã chấp nhận và đã mở lại. Không đưa vào `library.bib`.
- Không sửa dictionary, SIM, bảng, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã nói tuổi và cỡ sỏi. Danh mục được yêu cầu đề xuất, chưa chấp nhận. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T25.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Ngày tính tuổi và cách làm tròn cỡ sỏi còn TODO.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt hoặc sửa đề xuất danh mục, nói ngày tính tuổi, hoặc yêu cầu sửa dictionary.

## ADR-060 — Ghi danh mục can thiệp chủ nhiệm đưa ra

- ID: `ADR-060`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với lời danh mục chủ nhiệm đưa ra; điểm stent JJ và kết cục còn mở

### Bối cảnh

Chủ nhiệm không chấp nhận đề xuất bốn mục. Khi được hỏi duyệt danh mục, chủ nhiệm trả lời bằng ba mục.

### Phương án được chọn

- Ghi nguyên văn vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`: “Mổ mở lấy sỏi; nội soi lấy sỏi; đặt stent JJ”.
- Đây là danh mục chủ nhiệm đưa ra, không phải chấp nhận đề xuất cũ.
- Không thêm tán sỏi ngoài cơ thể, lấy sỏi qua da, hay nội soi ổ bụng.
- Không gộp tán sỏi ngoài cơ thể vào “nội soi lấy sỏi”.
- Thủ thuật không khớp ba mục để còn mở, không tự xếp.
- Ghi lời mới về đặt stent JJ. Không tự quyết stent JJ có tính vào kết cục cần can thiệp lấy sỏi hay chỉ là một mục ghi nhận.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đưa danh mục bằng lời riêng. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T26.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm stent JJ và kết cục còn mở.

### Điều kiện xem xét lại

Khi chủ nhiệm nói đặt stent JJ có tính vào kết cục cần can thiệp lấy sỏi hay chỉ ghi nhận, hoặc yêu cầu sửa dictionary.

## ADR-061 — Đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp

- ID: `ADR-061`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu về đặt stent JJ mà chưa lấy sỏi và kết cục cần can thiệp.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Câu đã hỏi: đặt stent JJ mà chưa lấy sỏi có tính vào kết cục cần can thiệp lấy sỏi không?
- Chủ nhiệm trả lời: “Có tính”.
- Áp: đặt stent JJ mà chưa lấy sỏi vẫn tính vào kết cục cần can thiệp.
- Giữ danh mục đã ghi: mổ mở lấy sỏi; nội soi lấy sỏi; đặt stent JJ.
- Không tự thêm thủ thuật khác.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã xác nhận câu hỏi. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T27.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm stent JJ và kết cục không còn mở.
- Điều kiện xem xét lại của ADR-060 về điểm này đã được chủ nhiệm trả lời.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-062 — Ghi tuổi trên EMR và loại sỏi trên 10

- ID: `ADR-062`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời về tuổi tính trên EMR và sỏi trên 10.

### Phương án được chọn

- Ghi nguyên văn vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`: “Tuổi tính trên emr, sỏi >10 ví dụ 10,1 cung. Loại”.
- Chữ “cung” giữ đúng chữ đã viết; ý là cũng loại.
- Áp: tuổi tính trên EMR. Giữ lời cũ: chỉ tính >= 18 tuổi.
- EMR chưa được nói là lấy tuổi lúc nào. Không tự chọn ngày tính tuổi.
- Áp: sỏi > 10, ví dụ 10,1, cũng loại. Giữ lời cũ “kth dưới 10mm”.
- Cách đo vẫn là kích thước lớn nhất trên CT.
- Không tự đặt cách làm tròn ngoài ví dụ 10,1 đã nói.
- Lúc ghi lời này, hai lời chưa nói rõ sỏi đúng 10 mm.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã nói tuổi trên EMR và loại sỏi trên 10. Phần chưa nói không được tự điền.

### Hệ quả

- Task lúc đó là A-T28.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Ngày lấy tuổi trên EMR còn TODO.
- Cách làm tròn ngoài ví dụ 10,1 còn TODO.

### Điều kiện xem xét lại

Khi chủ nhiệm nói ngày lấy tuổi trên EMR, cách làm tròn ngoài ví dụ 10,1, hoặc yêu cầu sửa dictionary.

## ADR-063 — Nhận sỏi đúng 10 mm

- ID: `ADR-063`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu sỏi đúng 10 mm thì nhận hay loại.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Câu đã hỏi: sỏi đúng 10 mm thì nhận hay loại?
- Chủ nhiệm trả lời: “Nhận”.
- Áp: sỏi đúng 10 mm thì nhận.
- Giữ nguyên văn lời cũ “kth dưới 10mm” và lời “sỏi >10 ví dụ 10,1 cũng loại”.
- Không đổi cách đo kích thước lớn nhất trên CT.
- Không đổi “dưới 10 mm” thành “≤ 10 mm”.
- Không tự đặt cách làm tròn ngoài ví dụ 10,1.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã xác nhận câu hỏi. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T29.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm sỏi đúng 10 mm không còn mở.
- Ngày lấy tuổi trên EMR và cách làm tròn ngoài ví dụ 10,1 còn TODO.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, nói ngày lấy tuổi trên EMR, nói cách làm tròn ngoài ví dụ 10,1, hoặc yêu cầu sửa dictionary.

## ADR-064 — Tuổi trên EMR lấy tại thời điểm khám dùng thuốc

- ID: `ADR-064`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm trả lời câu tuổi trên hồ sơ điện tử lấy tại ngày nào.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Câu đã hỏi: tuổi trên hồ sơ điện tử lấy tại ngày nào?
- Chủ nhiệm trả lời: “Lấy tại thời điểm khám dùng thuốc”.
- Áp: tuổi trên EMR lấy tại thời điểm khám dùng thuốc.
- Giữ lời cũ: chỉ tính >= 18 tuổi; tuổi tính trên EMR.
- Không đổi “>= 18 tuổi” thành “trên 18”.
- Không tự chọn cách tính năm tuổi tròn.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE`.

### Lý do

Chủ nhiệm đã xác nhận câu hỏi. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T30.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm ngày lấy tuổi trên EMR không còn mở.
- Cách tính năm tuổi tròn còn TODO.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, nói cách tính năm tuổi tròn, hoặc yêu cầu sửa dictionary.

## ADR-065 — Ghi các mục đo lường còn lại, giữ mở phần chưa rõ

- ID: `ADR-065`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với các mục đã rõ; ba mục đang chờ làm rõ

### Bối cảnh

Chủ nhiệm trả lời các mục đo lường còn lại. Một số lời đã rõ. Ba lời chưa đủ để khóa.

### Phương án được chọn

- Ghi đúng lời chủ nhiệm vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Đã chốt: tuổi tính theo năm tuổi tròn trên hồ sơ điện tử: đúng.
- Đã chốt: cỡ sỏi làm tròn đến 0,1 mm: đúng.
- Đã chốt: nếu hồ sơ và phiếu phát thuốc ghi khác ngày, ngày bắt đầu là ngày dùng thuốc.
- Đã chốt: xác nhận hết sỏi bằng kết luận của bác sĩ chẩn đoán hình ảnh.
- Đã chốt: từ 2025 đến 12/2026 là hồi cứu; từ 01/2027 là tiến cứu. Không tự thêm ngày bắt đầu năm 2025.
- Đã chốt: bệnh viện có hẹn được CT hệ tiết niệu sau khi hết 30 viên: có.
- Đang chờ làm rõ: “lấy phim gần mốc 30 ngày nhất”. Không khóa thành quy tắc 30 ngày lịch.
- Đang chờ làm rõ: “Chưa hiểu câu hỏi” về thời gian đến CT. Giữ TODO.
- Đang chờ làm rõ: “Có” kèm ví dụ đau quá mức, NKTN, bệnh nhân không muốn điều trị nội khoa. Không khóa là đã thu thập biến cố không dẫn đến dừng.
- Giữ các quy tắc đã chốt trước đó.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Chủ nhiệm đã trả lời. Phần chưa rõ không được tự diễn giải.

### Hệ quả

- Task hiện tại là A-T31.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Ba mục đo lường còn đang chờ làm rõ.

### Điều kiện xem xét lại

Khi chủ nhiệm làm rõ ba mục còn mở, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-066 — Chọn ba đề xuất về phim, thời gian đến CT và biến cố không dẫn đến dừng

- ID: `ADR-066`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn cả ba đề xuất về chọn phim, thời gian đến CT và biến cố không dẫn đến dừng.

### Phương án được chọn

- Ghi đúng nội dung đã được chọn vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Chọn phim CT: lấy phim CT hệ tiết niệu có ngày chụp gần nhất với ngày hết 30 viên. “30 ngày” chỉ là tên của mốc hết 30 viên, không đổi thành 30 ngày lịch. Nếu hai phim cách ngày hết 30 viên bằng nhau, lấy phim chụp sau. Kết luận hết sỏi vẫn theo bác sĩ chẩn đoán hình ảnh.
- Thời gian đến CT: số ngày từ ngày dùng thuốc đến ngày chụp CT. Cách đếm là ngày chụp trừ ngày dùng thuốc. Nếu hồ sơ và phiếu phát thuốc khác ngày, ngày bắt đầu vẫn là ngày dùng thuốc. Ngày đái ra sỏi không dùng để tính. Tính cho mọi người đã có phim CT sau điều trị, kể cả khi phim còn sỏi.
- Biến cố không dẫn đến dừng: có thu thập. Đau quá mức và nhiễm khuẩn tiết niệu vẫn thuộc nhóm lý do dừng đã chốt. Bệnh nhân không muốn điều trị nội khoa ghi là không tiếp tục điều trị. Biến cố không dẫn đến dừng là những gì hồ sơ hoặc bệnh nhân ghi nhận mà bệnh nhân vẫn uống đủ 30 viên. Chưa lập danh mục cố định tác dụng phụ của thuốc.
- Giữ các quy tắc đã chốt trước đó.
- Xóa ba TODO đã được thay bằng quy tắc.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Chủ nhiệm đã chọn cả ba đề xuất. Phần chưa nói không được tự điền.

### Hệ quả

- Task hiện tại là A-T32.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Ba TODO chọn phim, thời gian đến CT và biến cố không dẫn đến dừng không còn mở.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-067 — Ghi điểm 4, 6 và 8 đã chốt bằng ba đề xuất

- ID: `ADR-067`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Mục “Đang chờ làm rõ” vẫn ghi điểm 4, 6 và 8 là chưa khóa, dù chủ nhiệm đã chọn ba đề xuất.

### Phương án được chọn

- Giữ nguyên văn lời cũ trong `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Sửa mục đó để nói điểm 4, 6 và 8 đã được chốt bằng ba đề xuất chủ nhiệm chọn.
- Không đổi quy tắc đã chốt.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Ba đề xuất đã được chọn. Mục đang chờ làm rõ không được tiếp tục ghi ba điểm này là chưa khóa.

### Hệ quả

- Task hiện tại là A-T33.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Điểm 4, 6 và 8 không còn là điểm chưa khóa.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-068 — Ghi chín câu trả lời; ba đề xuất chưa khóa

- ID: `ADR-068`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với các mục đã rõ; hai mục còn mở; ba đề xuất chưa khóa

### Bối cảnh

Chủ nhiệm trả lời chín mục. Một số lời đã đủ để chốt. Hai lời chưa đủ để khóa. Ba mục chủ nhiệm yêu cầu đề xuất.

### Phương án được chọn

- Ghi đúng lời chủ nhiệm vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Đã chốt: kết luận phim không rõ thì loại khỏi nghiên cứu.
- Đã chốt: phần hồi cứu bắt đầu từ tháng 01/2025. Giữ “Từ 01/2025”. Không thêm ngày 01.
- Đã chốt: đã có CT mà không liên lạc lại được thì đánh dấu mất theo dõi.
- Đã chốt: có so sánh giữa các nhóm, đúng các ví dụ chủ nhiệm nêu. Không tự chọn kiểm định.
- Chưa chốt: “Ghi thêm”. Không tự hiểu là ghi vào danh mục can thiệp hay chỉ ghi tên thủ thuật.
- Chưa chốt: “Chắc chắn đủ”. Không tự hiểu là hồ sơ luôn có giới.
- ĐỀ XUẤT chưa khóa: mã nghiên cứu; một lý do chính; ngưỡng đau không kiểm soát.
- Không giữ số 5 như quy tắc đã chốt.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Chủ nhiệm đã trả lời. Phần chưa rõ không được tự diễn giải. Đề xuất không được khóa khi chủ nhiệm chưa chọn.

### Hệ quả

- Task hiện tại là A-T34.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Hai mục “Ghi thêm” và “Chắc chắn đủ” còn mở.
- Ba đề xuất chờ chủ nhiệm chọn.

### Điều kiện xem xét lại

Khi chủ nhiệm làm rõ hai mục còn mở, chọn đề xuất, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-069 — Chọn ba đề xuất về mã, lý do chính và đau không kiểm soát

- ID: `ADR-069`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn ba đề xuất về mã nghiên cứu, một lý do chính khi nhiều lý do dừng, và đau không kiểm soát. Hai mục “Ghi thêm” và “Chắc chắn đủ” vẫn mở.

### Phương án được chọn

- Ghi đúng nội dung đã được chọn vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Mã nghiên cứu: mỗi người một mã `NC-` và bốn chữ số theo thứ tự vào nghiên cứu, ví dụ `NC-0001`. Mã không lấy từ họ tên, số hồ sơ hay địa chỉ. Bảng đối chiếu định danh giữ ngoài bộ phân tích và ngoài Git.
- Khi có nhiều lý do dừng, chọn một lý do chính theo thứ tự: nhiễm khuẩn, rồi đau không kiểm soát, rồi chức năng thận xấu đi. Vẫn ghi đủ các lý do đã có. Can thiệp ghi riêng, không đưa vào thứ tự lý do dừng. Không dùng đề xuất cũ có can thiệp ở vị trí thứ tư.
- Đau không kiểm soát: chỉ dùng nhập viện điều trị vì đau, và quá 2 lần đặt voltarel trong ngày. Số 5 không phải quy tắc. Giữ nguyên văn lời cũ có số 5, nhưng không áp số 5.
- Giữ mở: “Ghi thêm”; “Chắc chắn đủ”. Không tự điền.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Chủ nhiệm đã chọn cả ba đề xuất. Hai mục chưa đủ rõ không được tự điền.

### Hệ quả

- Task hiện tại là A-T35.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- “Ghi thêm” và “Chắc chắn đủ” còn mở.

### Điều kiện xem xét lại

Khi chủ nhiệm làm rõ hai mục còn mở, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-070 — Làm rõ “Can thiệp khác” và giới trên hồ sơ

- ID: `ADR-070`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm làm rõ hai mục còn mở sau A-T35. Câu đã hỏi về “Ghi thêm”, chủ nhiệm trả lời “Ghi là Can thiệp khác”. Câu đã hỏi về giới, chủ nhiệm trả lời “Đúng vậy”.

### Phương án được chọn

- Ghi đúng câu hỏi đã hỏi và câu trả lời vào `docs/bien-phan-tich-trinh-bay-vong-moi.md`.
- Thủ thuật đã làm mà không khớp mổ mở lấy sỏi, nội soi lấy sỏi, hoặc đặt stent JJ thì ghi là “Can thiệp khác”. Giữ nguyên văn cụm này. Không tự thêm tên thủ thuật cụ thể vào danh mục. Không tự thêm tán sỏi ngoài cơ thể, lấy sỏi qua da, hay nội soi ổ bụng.
- Giữ lời cũ: chỉ định chưa làm thủ thuật không tính là đã can thiệp; đặt stent JJ mà chưa lấy sỏi vẫn tính là can thiệp.
- Giới lấy từ hồ sơ. Hồ sơ luôn có giới. Không đặt quy tắc khi thiếu giới.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Chủ nhiệm đã làm rõ hai mục còn mở bằng đúng lời đã trả lời.

### Hệ quả

- Task hiện tại là A-T36.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- TODO còn lại chỉ gồm mục chủ nhiệm chưa nói.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, trả lời TODO còn lại, hoặc yêu cầu sửa dictionary.

## ADR-071 — Sửa câu cũ còn nói chủ nhiệm chưa nói khi lời sau đã chốt

- ID: `ADR-071`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Sau A-T36, hồ sơ biến còn vài câu cũ nói chủ nhiệm chưa nói, trong khi lời sau đã chốt. Ví dụ cách làm tròn cỡ sỏi và năm tuổi tròn.

### Phương án được chọn

- Giữ nguyên văn lời cũ.
- Thêm câu nói phần sau đã chốt.
- Không đổi quy tắc đã chốt.
- Không tự điền TODO còn lại: kiểm định thống kê; mất theo dõi còn trong mẫu phân tích hay không; tiêu chuẩn chọn loại chi tiết; điểm a; duyệt bộ biến và bộ bảng.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Câu cũ còn nói chủ nhiệm chưa nói sẽ làm người đọc hiểu sai trạng thái hiện tại.

### Hệ quả

- Task hiện tại là A-T37.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- TODO còn lại không đổi.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt kế hoạch, trả lời TODO còn lại, hoặc yêu cầu sửa dictionary.

## ADR-072 — Ghi bốn câu về mất theo dõi, xác nhận hết sỏi, kiểm định và tiêu chuẩn chọn loại

- ID: `ADR-072`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với hai lời đã chốt; mất theo dõi còn mở; đề xuất kiểm định chưa khóa

### Bối cảnh

Chủ nhiệm trả lời bốn câu. Hai lời đủ rõ để chốt. Một lời còn mở. Chủ nhiệm yêu cầu đề xuất kiểm định.

### Phương án được chọn

- Chốt lời: “Chỉ xác nhận hết sỏi dựa vào CT. Không có CT thì chưa tính hết sỏi dù đã đái ra sỏi.” Giữ nguyên văn lời hồi cứu cũ. Không xóa lời cũ. Điểm a lấy lời mới này để xác nhận hết sỏi.
- Chốt: chủ nhiệm trả lời “Không” khi hỏi còn tiêu chuẩn chọn hoặc loại nào cần thêm. Không thêm tiêu chuẩn chọn hoặc loại ngoài các lời đã ghi.
- Để mở lời: “Nếu là bn hồi cứu thì có gì ghi cái đó”. Không tự hiểu là giữ hay loại khỏi mẫu phân tích.
- Soạn đề xuất kiểm định, chưa khóa. Bám ba so sánh đã nêu. Ghi chú 15 nguồn đã chấp nhận trong repo không nêu tên kiểm định. Đề xuất phương pháp, không phải lời chủ nhiệm. Không bịa p hay ngưỡng.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Ghi đúng lời chủ nhiệm. Phần chưa rõ không được tự điền. Đề xuất chỉ để chủ nhiệm chọn.

### Hệ quả

- Task hiện tại là A-T38.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Mất theo dõi còn mở. Đề xuất kiểm định chưa khóa.

### Điều kiện xem xét lại

Khi chủ nhiệm làm rõ mất theo dõi, chọn đề xuất kiểm định, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-073 — Người hồi cứu đã có CT mà mất theo dõi vẫn vào mẫu phân tích kết cục

- ID: `ADR-073`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN` với phần hồi cứu; phần tiến cứu chưa nói; đề xuất kiểm định chưa khóa

### Bối cảnh

Chủ nhiệm làm rõ phần hồi cứu sau lời còn mở “Nếu là bn hồi cứu thì có gì ghi cái đó”.

### Phương án được chọn

- Câu đã hỏi: người hồi cứu đã có phim CT nhưng được đánh dấu mất theo dõi vẫn được tính vào mẫu phân tích kết cục vì đã có phim CT, đúng không? Chủ nhiệm trả lời: “Đúng”.
- Áp: người hồi cứu đã có phim CT, dù được đánh dấu mất theo dõi, vẫn vào mẫu phân tích kết cục.
- Ghi những gì hồ sơ còn có, theo lời trước.
- Không có CT thì vẫn loại khỏi nghiên cứu. Hết sỏi vẫn chỉ xác nhận bằng CT.
- Không tự mở rộng quy tắc này sang nhánh tiến cứu. Phần tiến cứu ghi rõ là chủ nhiệm chưa nói.
- Giữ quy tắc vừa chốt. Đề xuất kiểm định vẫn chưa khóa.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Ghi đúng lời chủ nhiệm. Không mở rộng sang phần chưa nói.

### Hệ quả

- Task hiện tại là A-T39.
- Bước biến vẫn chờ chủ nhiệm duyệt.
- Mẫu số phần hồi cứu đã rõ phần mất theo dõi khi đã có CT. Phần tiến cứu còn mở. Đề xuất kiểm định chưa khóa.

### Điều kiện xem xét lại

Khi chủ nhiệm nói về người tiến cứu đã có CT mà mất theo dõi, chọn đề xuất kiểm định, duyệt kế hoạch, hoặc yêu cầu sửa dictionary.

## ADR-074 — Chốt kiểm định Chi-square và Fisher exact; mất theo dõi tiến cứu giống hồi cứu

- ID: `ADR-074`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn hai mục còn mở sau A-T39.

### Phương án được chọn

- Kiểm định: chủ nhiệm chọn “Đồng ý đề xuất Chi-square và Fisher exact”. Áp đúng đề xuất đã hiện. Không đặt ngưỡng p. Không bịa p. Không tự đặt một con số cho “đủ tần số” hay “tần số ô nhỏ”. Đây là lựa chọn của chủ nhiệm trên đề xuất phương pháp. 15 nguồn đã chấp nhận không nêu tên kiểm định.
- Mất theo dõi tiến cứu: chủ nhiệm chọn “Có, giống người hồi cứu”. Người tiến cứu đã có phim CT, dù được đánh dấu mất theo dõi, vẫn vào mẫu phân tích kết cục. Không có CT thì vẫn loại khỏi nghiên cứu. Hết sỏi vẫn chỉ xác nhận bằng CT.
- Giữ các quy tắc đã chốt.
- Không sửa dictionary, SIM, bảng, `library.bib`, protocol.
- Không đóng bước biến.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Ghi đúng lựa chọn chủ nhiệm. Không bịa p hay ngưỡng tần số.

### Hệ quả

- Task hiện tại là A-T40.
- Chỉ còn chờ chủ nhiệm duyệt bộ biến và bộ bảng.
- Bước biến vẫn chưa đóng.

### Điều kiện xem xét lại

Khi chủ nhiệm duyệt hoặc sửa bộ biến và bộ bảng, hoặc yêu cầu sửa dictionary.

## ADR-075 — Chủ nhiệm duyệt bộ biến và mười tiêu đề bảng

- ID: `ADR-075`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm duyệt bộ biến và mười tiêu đề bảng. Câu trên form: “Duyệt bộ biến và mười tiêu đề bảng”. Hồ sơ biến vòng mới không còn mục đo lường chờ làm rõ.

### Phương án được chọn

- Ghi: chủ nhiệm duyệt phần định nghĩa và cách đo của từng biến, và duyệt mười tiêu đề trình bày đã hiện.
- Không đổi nội dung đã duyệt.
- Ghi bước biến của vòng làm lại là đã duyệt, vì file không còn mục đo lường chờ làm rõ.
- Không lập dàn ý.
- Không đóng Phase A.
- Không mở phase khác.
- Không sửa dictionary, SIM, bảng kết quả, `library.bib`, protocol.
- Giữ khóa `LOCKED`. Chưa đánh `STALE` vì file protocol chưa đổi.

### Lý do

Ghi đúng việc duyệt. Không đổi nội dung đã duyệt. Không nhảy sang dàn ý hay phase khác.

### Hệ quả

- Task hiện tại là A-T41.
- Bước biến vòng làm lại đã duyệt.
- Phase A vẫn `DOING`.
- Việc còn lại trước khi lập dàn ý: lập dàn ý chưa làm; Phase A chưa đóng; protocol vòng mới chưa sửa; Phase B chưa mở lại và `library.bib` chưa sửa; dictionary chưa ghi.

### Điều kiện xem xét lại

Khi chủ nhiệm yêu cầu lập dàn ý, sửa nội dung đã duyệt, sửa protocol, mở phase khác, hoặc yêu cầu sửa dictionary.

## ADR-076 — Cập nhật protocol vòng mới và đánh STALE khóa cũ

- ID: `ADR-076`
- Ngày: `2027-01-01`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn cập nhật protocol vòng mới trước, chưa lập dàn ý. Nội dung vòng mới đã được duyệt. Protocol cũ vẫn ghi thiết kế một nhóm.

### Phương án được chọn

- Cập nhật protocol hiện có cho khớp vòng mới. Giữ tên đã khóa.
- Không lấy thiết kế cũ làm mặc định khi vòng mới đã thay.
- Không lập dàn ý mới. Dàn ý ngày 2026-12-31 chỉ còn là mốc cũ.
- Không đóng Phase A. Không mở phase khác.
- Đánh `locks.variables` và `locks.sim` thành `STALE` vì nội dung Phase A đổi và khóa cũ không còn khớp. Không tự mở khóa. Không tạo SIM mới.
- Không sửa dictionary, SIM, bảng kết quả, `library.bib`.

### Lý do

Protocol phải ghi nội dung đã duyệt. ADR-029 và bản đồ phase yêu cầu đánh STALE khi thượng nguồn đổi. Không im lặng giữ khóa cũ.

### Hệ quả

- Task hiện tại là A-T42.
- Protocol vòng mới đã cập nhật.
- Khóa biến và SIM cũ `STALE`.
- Dàn ý vòng mới chưa lập. Phase A vẫn `DOING`.

### Điều kiện xem xét lại

Khi chủ nhiệm yêu cầu lập dàn ý, mở khóa để làm lại dictionary hoặc SIM, hoặc sửa protocol.

## ADR-077 — Hai mục tiêu, đặt vấn đề, mốc chọn phim khi dừng sớm và quy tắc lấy sỏi trước CT

- ID: `ADR-077`
- Ngày: `2027-01-02`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm rà đề cương và duyệt hai mục tiêu nguyên văn, hướng viết lại đặt vấn đề, cùng hai quy tắc đo. Một số điểm khác chưa được duyệt.

### Phương án được chọn

- Bỏ mục tiêu chung trùng tên đề tài. Chỉ còn hai mục tiêu, ghi nguyên văn lời chủ nhiệm.
- Viết lại đặt vấn đề: an toàn và hiệu quả khi theo dõi điều trị nội khoa; hết sỏi phụ thuộc cách xác nhận; tại Đông Anh cần CT để trả lời tỷ lệ hết sỏi và tỷ lệ phải dừng vì biến cố. Chỉ dùng nguồn đã xác minh.
- Khi dừng thuốc trước viên thứ 30, mốc chọn phim CT hậu điều trị là ngày dừng thuốc.
- Nếu đã lấy sỏi trước phim CT hậu điều trị, không tính hết sỏi trên phim đó là đào thải do điều trị nội khoa. Ghi riêng can thiệp và kết quả CT. Đặt JJ đơn thuần vẫn là can thiệp nhưng chưa phải lấy sỏi.
- Không chốt CT đầu vào nhóm tiến cứu, cách tính tự dùng thuốc trên một tháng, chọn mẫu, cỡ mẫu, ngày kết thúc tiến cứu, đổi tiêu đề bảng, xếp đau vào hiệu quả hay an toàn.
- Giữ tên, thiết kế, kết cục đã khóa, ba so sánh, Chi-square và Fisher exact. Không đổi tiêu đề bảng.
- Không lập dàn ý. Không đóng Phase A. Khóa cũ giữ `STALE`. Không mở khóa.

### Lý do

Ghi đúng quyết định đã duyệt. Không điền điểm chủ nhiệm chưa duyệt.

### Hệ quả

- Task hiện tại là A-T43.
- Protocol ghi hai mục tiêu, đặt vấn đề và hai quy tắc mới.
- Khóa biến và SIM cũ vẫn `STALE`.
- Dàn ý vòng mới chưa lập. Phase A vẫn `DOING`.

### Điều kiện xem xét lại

Khi chủ nhiệm chốt các điểm còn mở, yêu cầu lập dàn ý, hoặc mở khóa để làm lại dictionary hoặc SIM.

## ADR-078 — Ngày kết thúc tiến cứu, CT đầu vào, tự dùng quá 30 viên, tuyển liên tiếp và đau không dừng điều trị

- ID: `ADR-078`
- Ngày: `2027-01-02`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm chọn năm điểm còn mở sau khi đề xuất. Hai mục tiêu đã duyệt giữ nguyên văn.

### Phương án được chọn

- Phần tiến cứu kết thúc hết tháng 08/2027.
- Tiến cứu cũng chỉ nhận khi có bằng chứng sỏi niệu quản đoạn xa trên CT hệ tiết niệu thường quy không tiêm thuốc cản quang lúc bắt đầu điều trị, cùng cách hồi cứu đã khóa.
- Loại khi đã tự dùng quá 30 viên trước ngày bắt đầu theo dõi. Hồ sơ chỉ ghi hơn một tháng mà không đếm được số viên thì chưa áp quy tắc, không tự điền số viên. Không đổi thành 30 ngày lịch.
- Tuyển liên tiếp, lấy hết người đủ tiêu chuẩn. Hồi cứu 01/2025 đến 12/2026. Tiến cứu 01/2027 đến hết 08/2027. Không tính cỡ mẫu trước. Không ghi số cỡ mẫu.
- Giữ nguyên văn hai mục tiêu. Vẫn đo đau và dùng giảm đau. Không xếp đau không làm dừng điều trị vào một mục tiêu. Đau không kiểm soát vẫn là lý do dừng đã khóa.
- Không đổi tiêu đề bảng. Không lập dàn ý. Không đóng Phase A. Khóa cũ giữ `STALE`. Không mở khóa.

### Lý do

Ghi đúng lựa chọn của chủ nhiệm. Không bịa cỡ mẫu.

### Hệ quả

- Task hiện tại là A-T45.
- Protocol ghi năm điểm đã chọn.
- Khóa biến và SIM cũ vẫn `STALE`.
- Dàn ý vòng mới chưa lập. Phase A vẫn `DOING`.

### Điều kiện xem xét lại

Khi chủ nhiệm yêu cầu lập dàn ý, đổi tiêu đề bảng, hoặc mở khóa để làm lại dictionary hoặc SIM.

## ADR-079 — Duyệt đề cương hiện tại và lập dàn ý chi tiết vòng mới

- ID: `ADR-079`
- Ngày: `2027-01-02`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm duyệt đề cương hiện tại và yêu cầu lập dàn ý chi tiết vòng mới.

### Phương án được chọn

- Lập dàn ý tại `docs/protocol/de-cuong-chi-tiet.md` từ protocol và hồ sơ biến đã duyệt.
- Giữ tên, hai mục tiêu, thiết kế, các mốc đo đã khóa, mười tiêu đề bảng, Chi-square và Fisher exact.
- Không bịa số liệu hay nguồn. Ô chưa có giữ TODO.
- Không đóng Phase A. Không mở khóa. Không sửa dictionary, SIM, `library.bib`.

### Lý do

Chủ nhiệm đã duyệt đề cương và cho lập dàn ý. Cổng Phase A vẫn chờ xác nhận đóng.

### Hệ quả

- Task hiện tại là A-T46.
- Dàn ý vòng mới đã lập.
- Phase A vẫn `DOING`.
- Khóa biến và SIM cũ vẫn `STALE`.

### Điều kiện xem xét lại

Khi chủ nhiệm xác nhận đóng Phase A, đổi nội dung đề cương, hoặc mở khóa để làm lại dictionary hoặc SIM.

## ADR-080 — Viết lại đặt vấn đề và thêm dàn ý tổng quan tài liệu

- ID: `ADR-080`
- Ngày: `2027-01-02`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

Chủ nhiệm đồng ý dàn ý, nhưng yêu cầu viết lại đặt vấn đề cho liền mạch, khái quát vấn đề và lý do nghiên cứu từ vị trí bác sĩ khoa ngoại tổng hợp, và yêu cầu thấy tổng quan tài liệu trên dàn ý.

### Phương án được chọn

- Viết lại đặt vấn đề tại `docs/protocol/de-cuong-chi-tiet.md` và đồng bộ `docs/protocol/p1-van-de-pico-muc-tieu.md`.
- Thêm mục tổng quan tài liệu đánh số, theo chủ đề, trước phần phương pháp. Không viết chương tổng quan đầy đủ.
- Giữ tên, hai mục tiêu nguyên văn, thiết kế, các mốc đo đã khóa và mười tiêu đề bảng.
- Không thêm tiêu chuẩn đúng phác đồ cho nhánh tiến cứu.
- Không bịa số liệu hay nguồn. Không đóng Phase A. Không mở khóa. Không sửa dictionary, SIM, `library.bib`.

### Lý do

Chủ nhiệm đã đồng ý dàn ý nhưng chưa chấp nhận đặt vấn đề hiện tại, và chưa thấy tổng quan tài liệu trên dàn ý.

### Hệ quả

- Task hiện tại là A-T47.
- Đặt vấn đề đã viết lại. Dàn ý tổng quan tài liệu đã có.
- Phase A vẫn `DOING`.
- Khóa biến và SIM cũ vẫn `STALE`.

### Điều kiện xem xét lại

Khi chủ nhiệm xác nhận đóng Phase A, đổi nội dung đề cương, hoặc mở khóa để làm lại dictionary hoặc SIM.

## ADR-081 — Rút gọn đặt vấn đề cho liền mạch

- ID: `ADR-081`
- Ngày: `2027-01-02`
- Trạng thái: `CHẤP_NHẬN`

### Bối cảnh

A-T47 chưa đạt yêu cầu liền mạch. Đặt vấn đề còn giống tổng quan thu nhỏ, đoạn dài, và hai mục tiêu bị ghi hai lần.

### Phương án được chọn

- Rút gọn đặt vấn đề còn khoảng 450–600 từ, theo mạch lâm sàng từ khoa Ngoại tổng hợp.
- Kết bằng tên đề tài rồi hai mục tiêu đánh số. Mỗi mục tiêu chỉ ghi một lần trong mỗi file.
- Giữ dàn ý tổng quan trước phần phương pháp.
- Không đổi lời hai mục tiêu, mười tiêu đề bảng, khóa, phase, SIM hay `library.bib`.

### Hệ quả

- Task hiện tại là A-T48.
- Phase A vẫn `DOING`.
- Khóa cũ vẫn `STALE`.
- Cùng ngày, đặt vấn đề được sửa tiếp: tần suất theo thực hành tiết niệu chung; khoảng trống gắn với tài liệu đã tìm; câu hỏi tư vấn tại chỗ; can thiệp thuộc hiệu quả; hỗ trợ đào thải tách khỏi cấp cứu. Không đổi hai mục tiêu hay mười tiêu đề bảng.

### Điều kiện xem xét lại

Khi chủ nhiệm xác nhận đóng Phase A, đổi nội dung đề cương, hoặc mở khóa để làm lại dictionary hoặc SIM.
















