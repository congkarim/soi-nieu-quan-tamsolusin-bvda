# Quy tắc làm việc cho coding agent

File này là điểm khởi động của coding agent trong repository `viet-luan-van-AI` — dự án quản lý quá trình xây dựng luận văn nghiên cứu khoa học theo AI Project OS `v1.0.0`.

## Trình tự khởi động

Mỗi phiên làm việc phải:

1. Đọc `AGENTS.md`.
2. Đọc `.ai/context.md`.
3. Đọc `.ai/roadmap.md`.
4. Đọc `.ai/task.md`.
5. Đọc `.ai/task-checklist.md`.
6. Đọc `.ai/plan.md`.
7. Đọc `.ai/decisions.md` khi task liên quan đến kiến trúc hoặc quyết định trước đây.
8. Chạy `git status --short`.
9. Đối chiếu trạng thái giữa `roadmap.md`, `task.md` và `task-checklist.md`.
10. Tóm tắt phase hiện tại, task hiện tại, tiến độ, việc tiếp theo và thay đổi Git ngoài phạm vi nếu có.

Không dựa vào lịch sử chat làm nguồn sự thật duy nhất. Ưu tiên nội dung hiện có trong repository.

## Vòng đời task

```text
TODO -> PLANNING -> DOING -> VERIFYING -> DONE -> HANDOFF
```

Mỗi task cần đi qua:

1. Xác định mục tiêu.
2. Xác định phạm vi và ngoài phạm vi.
3. Phân tích phương án trong `plan.md`.
4. Chốt phương án thực hiện.
5. Cụ thể hóa trong `task-checklist.md`.
6. Triển khai.
7. Chạy kiểm thử / kiểm tra.
8. Đối chiếu tiêu chí hoàn thành.
9. Cập nhật tài liệu.
10. Commit Git (trừ khi task hiện tại quy định rõ chưa commit).
11. Chuẩn bị task tiếp theo.

Không thực hiện nhiều task chỉ vì chúng có liên quan. Không tự chuyển phase khi chưa đạt tiêu chí chuyển phase trong `.ai/roadmap.md`.

## Definition of Done

Không đánh dấu task là `DONE` nếu chưa đủ:

- Đầu ra của task đã tồn tại.
- Tiêu chí chấp nhận đã đạt.
- Kiểm thử bắt buộc đã chạy và kết quả đã được ghi lại.
- Checklist không còn mục bắt buộc chưa hoàn thành.
- `roadmap.md`, `task.md`, `task-checklist.md` và `plan.md` đã được cập nhật.
- Quyết định dài hạn đã ghi vào `decisions.md` nếu có.
- Git diff đã được kiểm tra.
- Commit của task đã được tạo thành công — trừ khi task hiện tại ghi rõ “không tự commit”.

## Quy tắc Git

- Mọi công việc phải được quản lý bằng Git.
- Chạy `git status --short` trước khi stage.
- Không dùng `git add .` trong mọi trường hợp.
- Chỉ stage file thuộc phạm vi task.
- Không commit secret, token, mật khẩu, file `.env`, dữ liệu gốc nghiên cứu, hoặc thông tin định danh người bệnh.
- Không sửa, xóa hoặc reset thay đổi của người dùng ngoài phạm vi.
- Không force push; không sửa lịch sử Git nếu không có yêu cầu rõ ràng.
- Commit bằng tiếng Việt, UTF-8.
- Định dạng commit mặc định:

```text
[P<phase>-T<task>] <Mô tả kết quả>
```

Ví dụ:

```text
[P0-T1] Khởi tạo AI Project OS cho dự án luận văn
```

## Quy tắc nghiên cứu (bắt buộc)

- Không bịa số liệu, kết quả, giá trị p, bảng thống kê, tài liệu tham khảo, DOI/PMID/URL, tên tác giả, kết luận nghiên cứu, thông tin đơn vị đào tạo, hoặc yêu cầu định dạng của trường.
- Thông tin chưa có phải đánh dấu `TODO: Cần người dùng cung cấp` hoặc `CHƯA XÁC MINH`.
- Không biến giả định thành sự thật.
- Không đưa dữ liệu định danh người bệnh vào Git.
- Không sửa trực tiếp dữ liệu gốc; dữ liệu gốc là bất biến; mọi xử lý tạo bản dẫn xuất có thể tái lập.
- Không tự tải dữ liệu nghiên cứu lên dịch vụ bên ngoài.
- Không viết nội dung luận văn, không tự thêm tài liệu khoa học khi task không cho phép.
- Chi tiết vận hành: `docs/quality/quy-tac-an-toan-nghien-cuu.md` (ADR-005).

## Một nguồn nội dung (định hướng)

- Markdown là nguồn nội dung nghiên cứu chính.
- BibTeX (hoặc định dạng tham chiếu có cấu trúc) là nguồn tài liệu tham khảo.
- Script phân tích Python là nguồn tạo bảng, hình và kết quả thống kê (ADR-007; không dùng SPSS).
- Pipeline xuất bản đã chốt (ADR-006): Markdown → Pandoc → DOCX; PDF qua LibreOffice khi cần — xem `docs/requirements/pipeline-lam-viec.md`.
- Không duy trì bản thảo DOCX độc lập làm nguồn sự thật.

## Quy tắc kiến trúc

- Không tự ý thay đổi kiến trúc đã được chốt trong `.ai/decisions.md`.
- Ghi quyết định dài hạn vào `.ai/decisions.md`.
- Mỗi quyết định nên có ID, ngày, bối cảnh, phương án, lựa chọn, lý do, hệ quả và điều kiện xem xét lại.
- Không tạo file trạng thái trùng vai trò ngoài `.ai/` (ví dụ không tạo `roadmap.md`, `task.md`, `plan.md` ở thư mục gốc).

## Quy tắc giao tiếp

- Không dựa vào lịch sử chat làm nguồn sự thật duy nhất.
- Ưu tiên source code, config và tài liệu trong repository.
- Không hỏi lại thông tin đã có trong file quản lý.
- Khi có thể tự kiểm tra bằng lệnh hoặc file, kiểm tra trước khi hỏi.
- Báo cáo ngắn gọn theo kết quả thực tế.
- Không tuyên bố hoàn thành nếu chưa kiểm thử / kiểm tra theo tiêu chí task.

## Luận văn y khoa — quy tắc agent

Khi nhiệm vụ liên quan đến rà soát, sửa, viết lại hoặc hoàn thiện luận văn/nghiên cứu y khoa, hãy sử dụng skill `medical-thesis-review`.

Nguồn skill (một lõi, không sửa `SKILL.md` khi cài): `medical-thesis-review-skill/medical-thesis-review/`.
Gắn tool (symlink, ADR-019):

- Codex: `.agents/skills/medical-thesis-review/`
- Cursor: `.cursor/skills/medical-thesis-review/`

Khi nhiệm vụ liên quan đến **bố cục / dàn trang / trình bày bản in** luận văn (PDF/DOCX), hãy sử dụng skill `bo-cuc-luan-van` (**v1.2**).

Nguồn skill (một lõi, không sửa `SKILL.md` khi cài): `bo-cuc-luan-van-skill/bo-cuc-luan-van/`.
Gắn tool (symlink, ADR-020):

- Codex: `.agents/skills/bo-cuc-luan-van/`
- Cursor: `.cursor/skills/bo-cuc-luan-van/`

Số trang theo `page_number.position` trong YAML dự án (đề tài này: dưới-phải). Front matter / mục lục / danh mục: `bo-cuc-luan-van/references/front-matter-va-so-trang.md`. Bảng nghiên cứu / mục lục không bullet / CHƯƠNG 5: `bo-cuc-luan-van/references/bang-nghien-cuu-va-muc-luc.md`.

### Phân vai skill

- **Rà soát / phản biện / hoàn thiện chương đã có** → `medical-thesis-review` (PLAN-FIRST, Layer A–F, khóa số liệu/citation).
- **Soạn đoạn văn mới / kiểm soát văn phong trước xuất bản** → `van-phong-hoc-thuat` (`.cursor/skills/van-phong-hoc-thuat/`).
- **Bố cục / dàn trang / bản in luận văn** → `bo-cuc-luan-van` (PLAN-FIRST, layout-only, 4 lớp sửa).
- Khi trùng nội dung vs bố cục: toàn vẹn khoa học của `medical-thesis-review` trước; layout chỉ sửa hình thức qua `bo-cuc-luan-van`.
- Khi trùng văn phong vs rà soát: tuân thủ PLAN-FIRST và toàn vẹn khoa học của `medical-thesis-review` trước; checklist văn phong vẫn áp dụng khi viết lại câu chữ.

### Quy tắc bắt buộc

1. **PLAN-FIRST:** trước mọi thay đổi nội dung, phải trình bày một plan chi tiết để người dùng hiểu phạm vi, các lớp kiểm tra, dữ kiện bị khóa, mức can thiệp và cách kiểm tra sau sửa.
2. Sau plan, nếu dữ liệu đủ thì thực hiện ngay; không hỏi xác nhận hình thức.
3. Không tự sửa/bịa số liệu, citation, p-value, follow-up, outcome hoặc phương pháp nghiên cứu.
4. Ưu tiên toàn vẹn khoa học trước văn phong.
5. Văn phong phải tự nhiên, học thuật, đúng tiếng Việt y khoa; tránh sáo ngữ và cấu trúc lặp kiểu AI.
6. Không tối ưu văn bản nhằm né AI detector hoặc plagiarism detector.
7. Khi có mâu thuẫn khoa học không thể giải quyết từ repo, đánh dấu `[CẦN XÁC MINH]` và giải thích ảnh hưởng.
