<!-- provenance: phase=C profile=SIM data_version=sim-v1.5 locked=true synced=2027-01-01 -->
# Bản đồ phase A–F

Áp dụng AI Project OS v2.0.0 (ADR-026). Tài liệu này là nguồn ánh xạ và định tuyến sửa đổi.

## 1. Sáu phase

| Phase | Tên | Cổng ra (gate) |
| --- | --- | --- |
| **A** | Vấn đề & đề cương | `docs/protocol/de-cuong-chi-tiet.md` đã chốt (PICO, thiết kế, chọn/loại, khung biến) |
| **B** | Tài liệu & trích dẫn | `references/library.bib` verified + evidence matrix + gap; trích dẫn Pandoc `[@key]` giải được |
| **C** | Biến số & dữ liệu | `LOCK-VAR` rồi `LOCK-SIM` (và sau này `LOCK-REAL`); bundle `analysis/outputs/<data_version>/` |
| **D** | Viết chương (.md) | Sáu chương không còn `TODO` bắt buộc; provenance khớp binding |
| **E** | Đóng gói bản SIM | PDF/DOCX profile SIM in được; layout PASS; dùng `LOCK-SIM` |
| **F** | Dữ liệu thật | Chỉ khi người dùng gửi data thật; PDF/DOCX profile REAL; dùng `LOCK-REAL` |

## 2. Ánh xạ từ mô hình cũ (0–11)

| Cũ | Mới |
| --- | --- |
| Phase 0 Khởi tạo | **A** (phần bootstrap) |
| Phase 1 Vấn đề / PICO | **A** |
| Phase 2 Pipeline tìm tài liệu (Hypergraph) | **B** |
| Phase 3 Khảo sát bằng chứng / khoảng trống | **B** |
| Phase 4 Đề cương & phương pháp | **A** |
| Phase 5 Công cụ & dictionary | **C** |
| Phase 6 Data sim / khóa | **C** |
| Phase 7 Phân tích thống kê | **C** |
| Phase 8 Viết luận văn | **D** |
| Phase 9 Kiểm tra chất lượng | **E** |
| Phase 10 Định dạng & xuất bản | **E** |
| Phase 11 Bảo vệ / lưu trữ | **E** (lưu trữ) |
| (không có) Data thật → in lại | **F** |

Mô hình template cũ 0–10 (không Hypergraph tách riêng): Phase 2 cũ ≈ **B**; Phase 3–4 cũ ≈ **A**/phương pháp; còn lại tương tự bảng trên.

## 3. Phụ thuộc

```text
A ──► B ──► D ──► E
A ──► C ──► D
         C.LOCK-SIM ──► E
         C.LOCK-REAL ──► F
E (khung SIM ổn) ──► F (chỉ thay số)
```

## 4. Định tuyến khi người dùng yêu cầu sửa

| Yêu cầu | Phase chính |
| --- | --- |
| Số liệu, biến số, mô phỏng, phân tích | **C** |
| Câu chữ / lập luận một chương | **D** |
| Tài liệu, trích dẫn, TLTK | **B** |
| Lề, font, số trang, mục lục, bản in | **E** |
| Mục tiêu, thiết kế, chọn/loại | **A** (kéo theo mở khóa C) |
| Nộp / xử lý dữ liệu thật | **F** |

Nếu không rõ → hỏi (ADR-031). Không đoán từ lịch sử chat.

## 5. Lan truyền STALE

| Sự kiện | Hiệu ứng |
| --- | --- |
| Đổi nội dung Phase A đã `DONE` | `locks.variables` → `STALE` (nếu đang LOCKED) |
| Đổi dictionary / mở `LOCK-VAR` | `locks.sim` → `STALE`; `locks.real` → `STALE` nếu phụ thuộc |
| Checksum file nguồn ≠ sha256 trong state | Khóa tương ứng → `STALE` |
| `LOCK-SIM` = `STALE` | Cấm build profile SIM “bản nộp”; chỉ được build sau khi khóa lại |
| `LOCK-REAL` = `STALE` hoặc `OPEN` | Cấm build profile REAL |

## 6. Agent theo phase

Xem `.ai/agents/registry.md`.
