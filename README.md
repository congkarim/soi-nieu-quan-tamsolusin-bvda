# Template luận văn — AI Project OS v2.0.0

Khung tái dùng để viết luận văn / đề tài y khoa theo **phase A–F**.

**Không viết đề tài trên chính repository template.** Clone hoặc copy sang thư mục mới, đổi tên, rồi mới điền thông tin đề tài.

Hướng dẫn chi tiết: `docs/requirements/huong-dan-clone-de-tai-moi.md` và `start.md`.

## Khởi động (trên thư mục đề tài mới)

1. Clone / copy template → đổi tên thư mục.
2. Điền `docs/requirements/thong-tin-can-cung-cap.md` và `start.md`.
3. Agent đọc `AGENTS.md` → `.ai/state.yaml` (nếu `active_phase` null thì **hỏi phase**).
4. Xem bản đồ phase: `docs/requirements/ban-do-phase-a-f.md`.
5. Sau khi xác nhận Phase A: smoke `./scripts/render-luan-van.sh --sim --pdf` trên stub trống số liệu.

## Lệnh thường dùng

```sh
python3 scripts/check_state.py
python3 scripts/stamp_provenance.py --check
./scripts/render-luan-van.sh --sim --pdf
```

## Profile xuất bản

- `--sim` (alias `--pre-data`): bản xem với `LOCK-SIM`
- `--real` (alias `--final`): bản data thật với `LOCK-REAL` (Phase F)
