# Registry agent — AI Project OS v2

Mỗi công việc chính có một hợp đồng trong thư mục này (ADR-027).  
Skill điều phối: `dieu-phoi-phase` — đọc `.ai/state.yaml`, hỏi khi `active_phase` null (ADR-031).

## Phase A — Vấn đề & đề cương

| Mã | File | Vai trò |
| --- | --- | --- |
| A1 | `A1-van-de-pico.md` | Vấn đề, PICO, mục tiêu |
| A2 | `A2-thiet-ke-chon-mau.md` | Thiết kế, chọn/loại, khung mẫu |
| A3 | `A3-dan-y-de-cuong.md` | Cổng ra: đề cương chi tiết |

## Phase B — Tài liệu & trích dẫn

| Mã | File | Vai trò |
| --- | --- | --- |
| B1 | `B1-tim-tai-lieu.md` | Protocol + search log |
| B2 | `B2-sang-loc-trich-xuat.md` | Matrix + gap |
| B3 | `B3-quan-tri-trich-dan.md` | BibTeX + citeproc |

## Phase C — Biến số & dữ liệu

| Mã | File | Vai trò |
| --- | --- | --- |
| C1 | `C1-bien-so-codebook.md` | Dictionary / codebook |
| C2 | `C2-mo-phong-du-lieu.md` | Sinh SIM |
| C3 | `C3-phan-tich-thong-ke.md` | Results bundle |
| C4 | `C4-kiem-dinh-va-khoa.md` | LOCK-VAR / SIM / REAL |

## Phase D — Viết chương

| Mã | File | Nguồn sự thật chính |
| --- | --- | --- |
| D1 | `D1-dat-van-de.md` | Protocol A |
| D2 | `D2-tong-quan.md` | evidence-matrix + library.bib |
| D3 | `D3-doi-tuong-phuong-phap.md` | protocol + LOCK-VAR dictionary |
| D4 | `D4-ket-qua.md` | `analysis/outputs/<data_version>/results.json` |
| D5 | `D5-ban-luan.md` | results + matrix |
| D6 | `D6-ket-luan-kien-nghi.md` | D4–D5 + mục tiêu |

Lớp cắt ngang văn phong: skill `van-phong-hoc-thuat`.  
Lớp cắt ngang bảng kết quả: skill `medical-results-tables-expert` (C3 sinh bundle; D4 nhận xét token; E1 QC bảng).

## Phase E — Đóng gói SIM

| Mã | File | Vai trò |
| --- | --- | --- |
| E1 | `E1-kiem-tra-chat-luong.md` | QC gates |
| E2 | `E2-bo-cuc-xuat-ban.md` | Layout + render SIM (`bo-cuc-luan-van`) |
| E3 | `E3-dong-goi-luu-tru.md` | Gói lưu trữ |

## Phase F — Dữ liệu thật

| Mã | File | Vai trò |
| --- | --- | --- |
| F1 | `F1-tiep-nhan-du-lieu-that.md` | Tiếp nhận / ẩn danh |
| F2 | `F2-phan-tich-that.md` | Analyze → bundle real |
| F3 | `F3-cap-nhat-ket-qua.md` | Binding REAL |
| F4 | `F4-xuat-ban-that.md` | Render REAL |
