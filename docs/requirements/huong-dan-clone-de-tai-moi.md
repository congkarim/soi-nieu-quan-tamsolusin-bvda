<!-- provenance: phase=C profile=SIM data_version=sim-v1.5 locked=true synced=2027-01-01 -->
# Hướng dẫn clone khung luận văn sang đề tài mới

Tài liệu vận hành để khởi tạo đề tài mới từ **template sạch** AI Project OS **v2.0.0** (phase A–F).

Cập nhật: `2026-12-31`.

**Không làm việc đề tài trên chính repo template.** Clone hoặc copy sang thư mục mới, rồi mới điền đề tài.

---

## 1. Nguyên tắc

| Lớp | Trên template | Khi sang đề tài mới |
| --- | --- | --- |
| AI Project OS (`.ai/*`, `AGENTS.md`, `state.yaml`) | Phase A–F đều `TODO`; `active_phase: null` | Giữ khung; mở Phase A sau khi người dùng xác nhận |
| Skills | Rà soát / bố cục / văn phong / phase A–F | Giữ nguyên |
| Pipeline MD → DOCX → PDF | Đủ build stub SIM | Giữ nguyên |
| Bản thảo, protocol, bib, data | Stub / trống | Điền theo đề tài mới; **không** copy từ đề tài cũ |
| ADR khung | 001–010, 019–020, 026–032 | Mang theo; đề tài được viết ADR mới khi khác mẫu |

```text
Template sạch (OS v2, stub MD, không số liệu)
        │ clone / copy mỗi đề tài
        ▼
Thư mục đề tài mới → điền form R* / start.md / context
        → smoke SIM trống số liệu
        → Phase A (vấn đề & đề cương)
```

Template này đã được tách sẵn. **Không** chạy lại `scripts/extract_luan_van_template.sh` để “tái tạo” template hiện tại — script đó là công cụ bảo trì lịch sử từ repo ví dụ.

---

## 2. Ba lớp keep / strip / rewrite

### 2.1. Lớp A — Tái sử dụng nguyên (khung)

- Pattern OS: `AGENTS.md`, `.ai/*`, `.ai/state.yaml`, `scripts/check_state.py`
- Skills: `medical-thesis-review-skill/`, `bo-cuc-luan-van-skill/`, `phase-*-skill/`, `dieu-phoi-phase-skill/`, `.cursor/skills/van-phong-hoc-thuat/` (+ symlink `.agents/skills/` / `.cursor/skills/`)
- Xuất bản: `scripts/build_pre_data.sh`, `format_docx.py`, `build_reference_docx.py`, `fill_list_page_numbers.py`, `render-luan-van.sh`
- Mẫu hình thức: `templates/format-luan-van.yaml`, `templates/reference-luan-van.docx`, `templates/Quy-dinh-LV-BSNT.pdf` (nếu cùng quy định BSNT)
- An toàn: `docs/quality/quy-tac-an-toan-nghien-cuu.md` + `.gitignore`
- Bootstrap: `start.md`, `docs/requirements/thong-tin-can-cung-cap.md`
- Cây thư mục: `data/`, `analysis/`, `manuscript/`, `references/` với README / stub

### 2.2. Lớp B — Không mang từ đề tài cũ sang đề tài mới

- Chương / front-matter / phụ lục / bài báo đã viết
- Protocol đã điền; bib / evidence matrix đã điền
- Dictionary, CSV/XLSX sim hoặc data thật, script phân tích gắn đề tài cũ
- PDF đạo đức và logo cơ quan của đề tài cũ
- Trạng thái phase `DONE` / khóa `LOCKED` của đề tài cũ

### 2.3. Lớp C — Giữ cấu trúc, viết lại khi có đề tài mới

- `.ai/context.md` từ thông tin đề tài mới
- Stub bìa (`manuscript/front-matter/bia.md`)
- `templates/format-luan-van.yaml` nếu đơn vị khác mẫu đang kèm
- Dictionary + pipeline phân tích theo biến số mới
- Logo (`templates/branding/`), PDF đạo đức (`docs/ethics/`), tạp chí nếu khác
- ADR-003 / 004 / 008: giữ nếu cùng mẫu; không thì viết ADR mới

Bố cục mặc định đề tài cơ sở (ADR-032): bìa → danh mục viết tắt → mục lục; **không** phụ bìa / lời cảm ơn / lời cam đoan; Kết luận và Khuyến nghị là hai heading riêng.

---

## 3. Template đã tách (không làm lại mỗi đề tài)

Thư mục template: repository này. Mỗi đề tài mới **clone hoặc copy** từ đây.

Lịch sử tách lần đầu (tham khảo, không chạy lại trên template hiện tại): copy khung, xóa nội dung đề tài ví dụ, reset `.ai/`, smoke build stub.

---

## 4. Mỗi đề tài mới — checklist bootstrap Phase A

1. Clone hoặc copy template → đổi tên thư mục + remote riêng. **Không** sửa đề tài trên repo template.
2. Điền `start.md` và `docs/requirements/thong-tin-can-cung-cap.md` (R1–R4b bắt buộc trước khi đi sâu Phase A).
3. Agent đọc `AGENTS.md` → `.ai/state.yaml`. Nếu `active_phase` là `null` thì hỏi phase (ADR-031). Sau khi người dùng xác nhận Phase A, cập nhật `.ai/context.md`; không suy diễn ô còn trống.
4. Thay logo (`templates/branding/`), PDF đạo đức (`docs/ethics/`), mẫu tạp chí nếu khác và đã có file.
5. Chỉnh stub bìa cho đúng cơ quan / tác giả (vẫn `TODO` chỗ chưa có). Không phụ bìa / cảm ơn / cam đoan (ADR-032).
6. Smoke build SIM **trống số liệu** — chỉ kiểm hình thức:
   `./scripts/render-luan-van.sh --sim --pdf`
7. Làm việc Phase A (vấn đề / PICO / đề cương). Commit đề tài: `[A-T<n>] …`.
8. **Không** copy chương, bảng kết quả, bib, hay data sim từ đề tài cũ.

---

## 5. Những gì không làm

- Không copy nguyên một repo đề tài cũ rồi chỉ sửa vài dòng bìa.
- Không mang data sim / inventory / freeze ID của đề tài khác.
- Không đánh dấu phase `DONE` chỉ vì template hoặc đề tài trước từng xong.
- Không commit raw / định danh / `.env`.
- Không chạy `extract_luan_van_template.sh` để ghi đè template đang dùng.

---

## 6. Checklist grep trước commit template hoặc dự án mới

```sh
rg -n 'Đông Anh|TVB|thoát vị|Nguyễn Chúc|DOT-2026|data_sim|455-QD|38 BN|FREEZE-2026' \
  --glob '!.git/**' || true

git ls-files '*.xlsx' '*.csv' '*.pdf'
```

Trên **template**, các chuỗi trên chỉ được còn trong ADR lịch sử, script extract, và chính lệnh grep này — không được còn trong manuscript / pipeline vận hành / checklist văn phong.

Trên **đề tài mới**, không còn file đề tài cũ. PDF được phép: quy định / tạp chí trong `templates/` và PDF đạo đức **của đề tài mới** khi đã có. Không còn xlsx / data sim đề tài cũ.

---

## 7. ADR khung mang sang template

Giữ: ADR-001 (OS), 002 (nội dung), 003 (BSNT nếu cùng mẫu), 004 (bài báo+LV nếu cùng gói), 005 (an toàn), 006 (pipeline), 007 (Python), 009 (profile xuất bản), 010 (LV_*), 019–020 (skills), 026–032 (OS v2 + bố cục đề tài cơ sở).

Không mang ADR vòng đời của đề tài ví dụ.

ADR-008 (chính sách tài liệu): giữ trên template làm điểm xuất phát; đề tài mới được viết lại.

Profile xuất bản hiện tại: **SIM** / **REAL** (alias `PRE_DATA` / `FINAL_REAL_DATA`).

---

## 8. Lệnh thường dùng sau clone

```sh
git status --short
python3 scripts/check_state.py
python3 scripts/stamp_provenance.py --check
./scripts/render-luan-van.sh --sim --pdf
```

Đọc tiếp: `AGENTS.md`, `.ai/state.yaml`, `.ai/context.md`, `docs/requirements/ban-do-phase-a-f.md`, `docs/requirements/pipeline-lam-viec.md`.
