# Skill điều phối phase (dieu-phoi-phase)

Use at the start of every session or whenever the user request does not clearly name a phase A–F.

## Bắt buộc (ADR-031)

1. Đọc `.ai/state.yaml`.
2. Nếu `active_phase` là `null` **hoặc** yêu cầu không map một-một sang một phase → **hỏi người dùng đang thao tác phase nào**. Không đoán từ lịch sử chat.
3. Nếu yêu cầu chạm nhiều phase → liệt kê phase liên quan và hỏi thứ tự / phase chính.
4. Sau khi người dùng xác nhận, có thể ghi `active_phase` vào state (khi task cho phép) và chuyển sang skill phase tương ứng.

## Bảng định tuyến nhanh

| Yêu cầu | Phase |
| --- | --- |
| Số liệu, biến, mô phỏng, phân tích | C |
| Câu chữ / lập luận chương | D |
| Tài liệu / trích dẫn | B |
| Layout / PDF in | E |
| Mục tiêu / thiết kế / chọn–loại | A |
| Data thật | F |

Chi tiết: `docs/requirements/ban-do-phase-a-f.md`.

## Không làm

- Tự đặt `active_phase` khi người dùng chưa nói rõ.
- Sửa nhiều phase trong một lượt không có kế hoạch handoff.
