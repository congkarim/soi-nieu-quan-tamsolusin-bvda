# medical-thesis-review skill

Skill dùng trong repo luận văn/nghiên cứu y khoa, ưu tiên tiếng Việt.

## Mục tiêu

- Rà soát khoa học và logic trước khi sửa câu chữ.
- Biên tập văn phong tự nhiên như người nghiên cứu thật viết.
- Bảo toàn số liệu và citation.
- Luôn PLAN-FIRST để người dùng hiểu rõ agent sẽ làm gì trước khi sửa.

## Cài cho Codex

Theo Agent Skills, một skill là thư mục chứa `SKILL.md`. Codex có hỗ trợ skills và `AGENTS.md` cho hướng dẫn cấp repo.

Gợi ý trong repo:

```text
repo/
├── AGENTS.md
└── .agents/
    └── skills/
        └── medical-thesis-review/
            ├── SKILL.md
            ├── references/
            └── templates/
```

Copy thư mục `medical-thesis-review/` vào `.agents/skills/medical-thesis-review/`.

Sau đó thêm nội dung `AGENTS.snippet.md` vào `AGENTS.md` của repo (không ghi đè các quy tắc hiện có).

## Cài cho Cursor

Cursor hỗ trợ `AGENTS.md` trong project root/subdirectory. Để dùng chung một lõi, giữ skill trong repo và thêm `AGENTS.snippet.md` vào `AGENTS.md` để agent biết khi nào phải đọc/áp dụng skill.

Nếu phiên bản Cursor của bạn hỗ trợ project Agent Skills, có thể copy cùng thư mục skill vào vị trí skills của Cursor; không chỉnh nội dung `SKILL.md`, nhờ đó Codex và Cursor dùng cùng workflow.

## Cách gọi

Ví dụ:

```text
Rà soát Chương 4 theo skill medical-thesis-review. Ưu tiên logic bàn luận và văn phong tự nhiên, không thay đổi số liệu.
```

Hoặc:

```text
Review toàn bộ luận văn. Lập plan chi tiết trước, sau đó sửa lần lượt theo chương. Đánh dấu mọi điểm cần xác minh khoa học.
```

## Mức sửa

- L1: proofread.
- L2: academic edit — mặc định.
- L3: structural rewrite.
- L4: scientific issue — không tự quyết định thay người nghiên cứu.
