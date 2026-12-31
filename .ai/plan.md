# Plan — C-T2

## Mục tiêu

Cập nhật dictionary và codebook theo xác nhận người dùng. Khóa LOCK-VAR nếu cổng Phase C đủ. Không khóa SIM.

## Phạm vi

Dictionary YAML, codebook, phiếu thu thập, script SIM cho quy tắc CT khi sỏi đã ra, file quản lý `.ai/`.

## Ngoài phạm vi

LOCK-SIM; viết chương; phân tích; dữ liệu thật; thêm biến ngoài protocol.

## Dữ kiện khóa

Protocol A. Xác nhận C-T2: nam/nu; tuổi năm tròn; cỡ mm trên CT không cản quang; không bắt buộc CT sau 1 tháng nếu sỏi đã ra; CT kết cục không cản quang; ngày sỏi ra theo người bệnh báo hoặc ngày khám; không thêm biến.

## Phương án

Cập nhật quy tắc trên biến hiện có. Không thêm cột. YAML + codebook khớp thì chạy `lock_data.py variables`. Không chạy khóa SIM.

## Agent

C1, C4. Không dùng C3. C2 chỉ chỉnh script để khớp quy tắc CT; không khóa SIM.

## Kiểm tra

YAML parse được. Codebook khớp YAML. `LOCK-VAR` = `LOCKED` (`var-v1.0`). `locks.sim` vẫn `OPEN`. `check_state.py` PASS. `stamp_provenance.py --check` PASS (35 files).
