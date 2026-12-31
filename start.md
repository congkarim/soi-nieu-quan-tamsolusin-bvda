# Prompt khởi động đề tài mới

Dùng file này **sau khi đã clone / copy template sang thư mục đề tài mới**.  
Không viết nội dung đề tài trên chính repository template.

AI Project OS **v2.0.0** đã có sẵn trong template. **Không cài lại.** Không dùng mô hình Phase 0–10 / task `P0-T1`.

---

## Việc agent phải làm ngay

1. Đọc `AGENTS.md`.
2. Đọc `.ai/state.yaml`.
3. Đọc `.ai/context.md`, `.ai/roadmap.md`, `.ai/task.md`, `.ai/task-checklist.md`, `.ai/plan.md`.
4. Đọc `docs/requirements/ban-do-phase-a-f.md` và `docs/requirements/thong-tin-can-cung-cap.md`.
5. Chạy `git status --short`.
6. Nếu `active_phase` là `null` → **hỏi người dùng đang thao tác phase nào** (ADR-031). Không đoán từ lịch sử chat.

Trên đề tài vừa clone, phase thao tác mặc định để bootstrap là **A** (Vấn đề & đề cương), sau khi người dùng xác nhận.

---

## Thông tin người dùng điền (không suy diễn)

Điền vào `docs/requirements/thong-tin-can-cung-cap.md`. Ô chưa biết giữ `TODO: Cần người dùng cung cấp`.

- Ý tưởng nghiên cứu: đánh giá hiệu quả đào thải sỏi niệu quản khi dùng tamsulosin 0,4 mg mỗi ngày trong 1 tháng
- Loại công trình: đề tài cơ sở
- Lĩnh vực: Thận Tiết niệu
- Tên đề tài chính thức: `TODO: Cần người dùng cung cấp` (tên tạm: Đánh giá hiệu quả đào thải sỏi niệu quản khi sử dụng tamsulosin 0,4 mg mỗi ngày trong 1 tháng tại Bệnh viện Đa khoa Đông Anh)
- Đơn vị / cơ quan: Bệnh viện Đa khoa Đông Anh
- Dữ liệu hiện có: dùng dữ liệu mô phỏng để hiểu cách trình bày kết quả nghiên cứu; dữ liệu thật sẽ báo sau

---

## Bootstrap Phase A (chỉ sau khi người dùng xác nhận phase A)

Phạm vi:

1. Cập nhật `.ai/context.md` bằng thông tin đã cung cấp; không điền thay người dùng.
2. Cập nhật stub bìa `manuscript/front-matter/bia.md` chỗ đã biết; chỗ chưa biết giữ `TODO`.
3. Logo / PDF đạo đức / mẫu trình bày: chỉ thay khi người dùng gửi file.
4. Smoke build hình thức: `./scripts/render-luan-van.sh --sim --pdf` (stub, chưa có số liệu).
5. Mở task Phase A đầu tiên trong `.ai/task.md`. Commit đề tài theo mẫu `[A-T<n>]`.

Không làm trong bootstrap:

- Không viết chương luận văn.
- Không tìm / không thêm tài liệu khoa học.
- Không bịa số liệu, citation, cỡ mẫu, kết luận.
- Không copy chương, bib, hay data từ đề tài cũ.
- Không ghép phụ bìa / lời cảm ơn / lời cam đoan (ADR-032).

Cổng ra Phase A: `docs/protocol/de-cuong-chi-tiet.md` đã chốt — xem `docs/requirements/ban-do-phase-a-f.md`.

---

## Lệnh thường dùng

```sh
git status --short
python3 scripts/check_state.py
python3 scripts/stamp_provenance.py --check
./scripts/render-luan-van.sh --sim --pdf
```
