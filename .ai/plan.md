# Plan — B-T3

Phase B đang `DOING`. Người dùng yêu cầu mở MEDLINE cho 30 PMID pending sau B-T2 và chỉ thêm BibTeX đã xác minh, liên quan sỏi ra / tamsulosin / MET.

Phạm vi: `references/library.bib`, `source-log.md`, `evidence-matrix.md`, `khoang-trong-nghien-cuu.md`, `notes/B-T3-trich-xuat.md`, file quản lý `.ai/`. Không đổi `active_phase`.

Ngoài phạm vi: viết chương; Phase C; đóng cổng B; trích toàn văn Việt Nam chưa mở; bịa DOI.

Phương án: efetch MEDLINE 30 PMID; include nếu xác minh và liên quan; exclude nếu chỉ sau tán sỏi; ghi chú tóm tắt thiếu hoặc mâu thuẫn.

Agent: B1, B2, B3. Kiểm tra: `check_state.py`, provenance.
