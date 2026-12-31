# Quy tắc làm việc cho coding agent

File này là điểm khởi động của coding agent trong repository template luận văn — AI Project OS **v2.0.0** (mô hình phase A–F, ADR-026).

## Trình tự khởi động

Mỗi phiên làm việc phải:

1. Đọc `AGENTS.md`.
2. Đọc `.ai/state.yaml` (nguồn sự thật máy đọc — ADR-028).
3. Đọc `.ai/context.md`.
4. Đọc `.ai/roadmap.md`.
5. Đọc `.ai/task.md`.
6. Đọc `.ai/task-checklist.md`.
7. Đọc `.ai/plan.md`.
8. Đọc `.ai/decisions.md` khi task liên quan đến kiến trúc hoặc quyết định trước đây.
9. Chạy `git status --short`.
10. Đối chiếu `state.yaml`, `roadmap.md`, `task.md`.
11. Tóm tắt phase hiện tại (`active_phase`), khóa dữ liệu, task, tiến độ, việc tiếp theo.

**Nếu `active_phase` là `null` hoặc yêu cầu không map rõ một phase A–F → hỏi người dùng trước khi sửa (ADR-031).** Không đoán từ lịch sử chat. Dùng skill `dieu-phoi-phase`.

Không dựa vào lịch sử chat làm nguồn sự thật duy nhất. Ưu tiên nội dung hiện có trong repository.

## Mô hình phase A–F

| Phase | Miền |
| --- | --- |
| A | Vấn đề & đề cương |
| B | Tài liệu & trích dẫn |
| C | Biến số & dữ liệu |
| D | Viết chương (.md) |
| E | Đóng gói bản SIM |
| F | Dữ liệu thật |

Chi tiết: `docs/requirements/ban-do-phase-a-f.md`. Hợp đồng agent: `.ai/agents/registry.md`.

### Định tuyến sửa đổi

- Số liệu / biến / mô phỏng / phân tích → **C**
- Câu chữ / lập luận chương → **D**
- Tài liệu / trích dẫn → **B**
- Layout / PDF → **E**
- Mục tiêu / thiết kế / chọn–loại → **A** (kéo theo STALE khóa C)
- Data thật → **F**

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
7. Chạy kiểm thử / kiểm tra (`check_state.py`, provenance, …).
8. Đối chiếu tiêu chí hoàn thành.
9. Cập nhật tài liệu + `state.yaml` nếu cần.
10. Commit Git (trừ khi task quy định chưa commit / người dùng chưa yêu cầu).
11. Chuẩn bị task tiếp theo.

Không thực hiện nhiều task chỉ vì chúng có liên quan. Không tự chuyển phase khi chưa đạt cổng trong `ban-do-phase-a-f.md`.

## Definition of Done

Không đánh dấu task là `DONE` nếu chưa đủ:

- Đầu ra của task đã tồn tại.
- Tiêu chí chấp nhận đã đạt.
- Kiểm thử bắt buộc đã chạy và kết quả đã được ghi lại.
- Checklist không còn mục bắt buộc chưa hoàn thành.
- `roadmap.md`, `task.md`, `task-checklist.md`, `plan.md` và `state.yaml` đã được cập nhật khi liên quan.
- Quyết định dài hạn đã ghi vào `decisions.md` nếu có.
- Git diff đã được kiểm tra.
- Commit của task đã được tạo thành công — trừ khi task / người dùng ghi rõ chưa commit.

## Quy tắc Git

- Mọi công việc phải được quản lý bằng Git.
- Chạy `git status --short` trước khi stage.
- Không dùng `git add .` trong mọi trường hợp.
- Chỉ stage file thuộc phạm vi task.
- Không commit secret, token, mật khẩu, file `.env`, dữ liệu gốc nghiên cứu, hoặc thông tin định danh người bệnh.
- Không sửa, xóa hoặc reset thay đổi của người dùng ngoài phạm vi.
- Không force push; không sửa lịch sử Git nếu không có yêu cầu rõ ràng.
- Commit bằng tiếng Việt, UTF-8.
- Định dạng commit:

```text
[OS-T<n>] <Mô tả>          # trên repo template
[<PHASE>-T<n>] <Mô tả>     # trên đề tài, ví dụ [C-T2]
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
- Khóa dữ liệu: ADR-029. Dấu xuất xứ + token bảng: ADR-030.

## Một nguồn nội dung (định hướng)

- Markdown là nguồn nội dung nghiên cứu chính.
- BibTeX là nguồn tài liệu tham khảo.
- Script phân tích Python là nguồn tạo bảng, hình và kết quả thống kê (ADR-007; không dùng SPSS). Bundle: `analysis/outputs/<data_version>/`.
- Pipeline xuất bản (ADR-006): Markdown → Pandoc → DOCX; PDF qua LibreOffice — `docs/requirements/pipeline-lam-viec.md`.
- Không duy trì bản thảo DOCX độc lập làm nguồn sự thật.

## Quy tắc kiến trúc

- Không tự ý thay đổi kiến trúc đã được chốt trong `.ai/decisions.md`.
- Ghi quyết định dài hạn vào `.ai/decisions.md`.
- Không tạo file trạng thái trùng vai trò ngoài `.ai/`.

## Quy tắc giao tiếp

- Không dựa vào lịch sử chat làm nguồn sự thật duy nhất.
- Ưu tiên source code, config và tài liệu trong repository.
- Không hỏi lại thông tin đã có trong file quản lý — **trừ** phase đang thao tác khi `active_phase` null (ADR-031).
- Khi có thể tự kiểm tra bằng lệnh hoặc file, kiểm tra trước khi hỏi.
- Báo cáo ngắn gọn theo kết quả thực tế.
- Không tuyên bố hoàn thành nếu chưa kiểm thử / kiểm tra theo tiêu chí task.

## Skills

| Skill | Khi nào |
| --- | --- |
| `dieu-phoi-phase` | Đầu phiên / không rõ phase |
| `phase-A` … `phase-F` | Làm việc trong phase tương ứng |
| `medical-results-tables-expert` | Thiết kế / sinh / kiểm bảng kết quả; tách năng lực thiết kế khác với cổng thống kê đề tài |
| `medical-thesis-review` | Rà soát / phản biện chương đã có |
| `van-phong-hoc-thuat` | Soạn / biên tập văn phong |
| `bo-cuc-luan-van` | Bố cục / dàn trang / bản in |

Symlink: `.cursor/skills/` và `.agents/skills/` (ADR-019/020/027).

### Quy tắc bắt buộc khi sửa luận văn

1. **PLAN-FIRST:** trước mọi thay đổi nội dung, trình bày plan (phạm vi, khóa, agent, kiểm tra).
2. Sau plan, nếu dữ liệu đủ thì thực hiện ngay; không hỏi xác nhận hình thức (trừ hỏi phase — ADR-031).
3. Không tự sửa/bịa số liệu, citation, p-value, outcome hoặc phương pháp.
4. Ưu tiên toàn vẹn khoa học trước văn phong.
5. Văn phong tự nhiên, học thuật, tiếng Việt y khoa; tránh sáo ngữ AI.
6. Không tối ưu nhằm né AI/plagiarism detector.
7. Mâu thuẫn không giải được từ repo → `[CẦN XÁC MINH]`.
