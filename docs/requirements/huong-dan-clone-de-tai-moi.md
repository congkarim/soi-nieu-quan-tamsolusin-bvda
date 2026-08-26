<!-- provenance: phase=OS profile=SIM data_version=none locked=false synced=2026-08-26 -->
# Hướng dẫn clone khung luận văn sang đề tài mới

Tài liệu vận hành cho giảng dạy / khởi tạo đề tài khác từ khung AI Project OS + pipeline in PDF đã chín trong repo ví dụ `viet-luan-van-AI`.

**Không** strip nội dung khoa học trong repo ví dụ. Repo ví dụ = sản phẩm đã in được. Điểm khởi đầu đề tài mới = **template sạch** (xem mục 3).

Cập nhật: `2026-08-16`.

---

## 1. Thực trạng và nguyên tắc

| Lớp | Trong repo ví dụ | Khi sang đề tài mới |
| --- | --- | --- |
| AI Project OS (`.ai/*`, `AGENTS.md`) | Phase 9+ theo đề tài thoát vị | Giữ **pattern**; reset trạng thái về Phase 0 |
| Skills (rà soát / bố cục / văn phong) | ADR-019/020 | Giữ nguyên |
| Pipeline MD → DOCX → PDF | Đã đủ in chuẩn | Giữ nguyên |
| Bản thảo, protocol, bib, data_sim | Khóa theo đề tài thoát vị / Đông Anh | **Không mang sang** |
| ADR | 001–010, 019–020 = khung; 011–018 = vòng đời đề tài ví dụ | Chỉ mang ADR khung |

```text
Repo ví dụ (giữ nguyên)
        │ extract / strip một lần
        ▼
Template sạch (Phase 0, stub MD, không số liệu)
        │ clone / copy mỗi đề tài
        ▼
Dự án đề tài mới → điền start.md / context → PRE_DATA trống → Phase 1+
```

---

## 2. Ba lớp keep / strip / rewrite

### 2.1. Lớp A — Tái sử dụng nguyên (khung)

- Pattern OS: `AGENTS.md`, vai trò file trong `.ai/` (không copy trạng thái Phase 9 của ví dụ)
- Skills: `medical-thesis-review-skill/`, `bo-cuc-luan-van-skill/`, `.cursor/skills/van-phong-hoc-thuat/` (+ symlink `.agents/` / `.cursor/`)
- Xuất bản: `scripts/build_pre_data.sh`, `format_docx.py`, `build_reference_docx.py`, `fill_list_page_numbers.py`, `render-luan-van.sh`
- Mẫu hình thức: `templates/format-luan-van.yaml`, `templates/reference-luan-van.docx`, `templates/Quy-dinh-LV-BSNT.pdf` (nếu cùng quy định BSNT)
- An toàn: nguyên tắc `docs/quality/quy-tac-an-toan-nghien-cuu.md` (đã generalize trên template) + `.gitignore` (không allowlist TVB/`data_sim`)
- Bootstrap: `start.md`, `docs/requirements/thong-tin-can-cung-cap.md` (ô trống)
- Cây thư mục: `data/`, `analysis/`, `manuscript/`, `references/` với README / stub

### 2.2. Lớp B — Bắt buộc strip (gắn đề tài ví dụ)

- Prose: `manuscript/chapters/`, `front-matter/`, `appendices/`, `article/`, `figures/` (nội dung đã điền)
- `docs/protocol/*` đã điền; báo cáo `docs/quality/p11*|p12*|p13*|DOT*|fingerprint*|…`
- `docs/ethics/*.pdf` của đề tài cũ; logo `templates/branding/logo-*` cơ quan cũ
- `references/library.bib` + notes/inbox/evidence matrix đã điền
- `data/dictionaries/*.yaml`, `data/templates/*TVB*`, `data/sim/data_sim.xlsx` (+ changelog đề tài cũ)
- Script phân tích/validate gắn đề tài cũ: `generate_p11_*`, `export/revise_data_sim*`, `clean_real_*`, `validate_p12_*` / `p13_*`, `fingerprint_*`, `generate_fig_*`, …
- Trạng thái `.ai/context.md` / `roadmap.md` (DONE Phase 9/16); ADR-011 … ADR-018

### 2.3. Lớp C — Giữ cấu trúc, viết lại khi có đề tài mới

- `.ai/context.md` từ thông tin đề tài mới
- `templates/format-luan-van.yaml`: chỉ đổi nếu khác quy định / tiêu đề mốc số trang
- `scripts/build_pre_data.sh`: danh sách file ghép (phụ lục I–N)
- `data/dictionaries/` + `analysis/pipeline/*` theo biến số mới
- Branding / cơ quan / tạp chí nếu khác mẫu đang kèm template
- ADR-003 / 004 / 008: giữ nếu cùng mẫu BSNT + gói bài báo; không thì viết ADR mới

---

## 3. Tách template một lần (đã thực hiện / tái lập)

Thư mục chuẩn (đã tạo): `/home/congnc/Code/luan-van-ai-template` (cạnh repo ví dụ).

1. Copy cây khung (không copy `.git` của ví dụ) → `git init` mới (tránh history số liệu/đề tài cũ).
2. Xóa lớp B; để stub Markdown `TODO: Cần người dùng cung cấp` đủ build PRE_DATA.
3. Reset `.ai/` về Phase 0; `decisions.md` chỉ ADR khung (000–007, 009–010, 019–020; giữ 003/004/008 nếu cùng mẫu BSNT/NCYH).
4. Dọn `.gitignore`: bỏ `!data/templates/*TVB*`, `!data/sim/data_sim.xlsx`.
5. Generalize mở đầu quy tắc an toàn (không khóa cứng một bệnh viện / một chuyên khoa).
6. Smoke-test: `MAKE_PDF=1 PROFILE=PRE_DATA ./scripts/build_pre_data.sh` (hoặc `./scripts/render-luan-van.sh --pre-data --pdf`).
7. Commit đầu: `[P0-T1] Khởi tạo template luận văn AI Project OS`.
8. Giữ bản hướng dẫn này trong template tại `docs/requirements/huong-dan-clone-de-tai-moi.md`.

Script tái lập (trong repo ví dụ): `scripts/extract_luan_van_template.sh`.

---

## 4. Mỗi đề tài mới — checklist bootstrap Phase 0

1. `git clone <template>` (hoặc copy thư mục template) → đổi tên thư mục + remote riêng.
2. Điền `start.md` và/hoặc `docs/requirements/thong-tin-can-cung-cap.md`:
   - tên đề tài, loại công trình, lĩnh vực, cơ quan, dữ liệu có/không, tạp chí (nếu có).
3. Agent đọc `AGENTS.md` → cập nhật `.ai/context.md` (P0-T2); không suy diễn ô còn trống.
4. Thay logo (`templates/branding/`), PDF đạo đức (`docs/ethics/`), mẫu tạp chí nếu khác.
5. Chỉnh bìa/phụ bìa stub cho đúng cơ quan / tác giả (vẫn `TODO` chỗ chưa có).
6. Smoke build PRE_DATA **trống số liệu** — chỉ kiểm hình thức.
7. Chỉ khi đó mới vào Phase 1 (câu hỏi / mục tiêu).
8. **Không** copy chương, bảng kết quả, bib, hay `data_sim` từ repo ví dụ thoát vị.

Dự án stub minh họa (đã bootstrap): `/home/congnc/Code/luan-van-ai-de-tai-moi` — Phase 0 / P0-T2; PRE_DATA trống số liệu; chờ điền đề tài thật trước Phase 1.

---

## 5. Những gì không làm

- Không `cp -a viet-luan-van-AI` rồi chỉ sửa vài dòng bìa.
- Không mang `data_sim.xlsx` / inventory / freeze ID / DOT-* sang đề tài khác.
- Không đánh dấu Phase 5–9 `DONE` chỉ vì template hoặc repo ví dụ từng `DONE`.
- Không commit raw / định danh / `.env`.

---

## 6. Checklist grep trước commit template hoặc dự án mới

```sh
rg -n 'Đông Anh|TVB|thoát vị|Nguyễn Chúc|DOT-2026|data_sim|455-QD|38 BN|FREEZE-2026' \
  --glob '!.git/**' || true

git ls-files '*.xlsx' '*.csv' '*.pdf'
```

Chỉ nên còn: PDF quy định / tạp chí trong `templates/` (và PDF đạo đức **của đề tài mới** khi đã có). Không còn xlsx TVB / `data_sim`.

---

## 7. ADR khung mang sang template

Giữ: ADR-000 (mẫu), 001 (OS), 002 (nội dung), 003 (BSNT nếu cùng mẫu), 004 (bài báo+LV nếu cùng gói), 005 (an toàn — nguyên tắc), 006 (pipeline), 007 (Python), 009 (PRE_DATA/FINAL), 010 (LV_*), 019–020 (skills).

Bỏ / không mang: ADR-011 … 018 (vòng đời sim / DOT / data_sim của đề tài ví dụ).

ADR-008 (chính sách tài liệu): giữ trên template làm điểm xuất phát; đề tài mới được phép viết lại.

---

## 8. Lệnh thường dùng sau clone

```sh
git status --short
MAKE_PDF=1 PROFILE=PRE_DATA ./scripts/build_pre_data.sh
# hoặc
./scripts/render-luan-van.sh --pre-data --pdf
```

Đọc tiếp: `AGENTS.md`, `.ai/context.md`, `docs/requirements/pipeline-lam-viec.md`.
