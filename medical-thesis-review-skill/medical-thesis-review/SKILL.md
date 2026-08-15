---
name: medical-thesis-review
description: "Dùng khi người dùng yêu cầu rà soát, phản biện, biên tập, sửa, viết lại hoặc hoàn thiện luận văn, luận án, đề tài nghiên cứu, báo cáo khoa học y khoa bằng tiếng Việt. Skill bắt buộc PLAN-FIRST: phải trình bày kế hoạch chi tiết, phạm vi, vấn đề dự kiến, mức can thiệp và cách kiểm tra trước khi chỉnh sửa nội dung. Sau đó mới thực hiện sửa theo từng phần, bảo toàn số liệu, tài liệu tham khảo và logic khoa học; ưu tiên văn phong tự nhiên như người nghiên cứu thật viết, không sáo ngữ AI và không bịa thông tin."
---

# Medical Thesis Review — Vietnamese

## 1. Mục tiêu

Rà soát và biên tập luận văn/nghiên cứu y khoa theo 4 trục đồng thời:

1. **Đúng khoa học**: không làm sai thiết kế nghiên cứu, định nghĩa biến, mẫu số, số liệu, kết quả, diễn giải thống kê hoặc mức độ bằng chứng.
2. **Đúng logic luận văn**: mục tiêu → phương pháp → kết quả → bàn luận → kết luận phải liên kết nhất quán.
3. **Đúng văn phong học thuật tiếng Việt**: rõ, tự nhiên, tiết chế, có nhịp câu như người nghiên cứu thật viết.
4. **Có thể kiểm tra**: mọi thay đổi quan trọng phải truy ngược được lý do; không âm thầm sửa dữ liệu hoặc thêm nguồn.

## 2. Quy tắc bất biến: PLAN-FIRST

**MỌI yêu cầu có hành động sửa/viết lại đều phải bắt đầu bằng một kế hoạch chi tiết trước khi chỉnh nội dung. Không được bỏ qua kể cả khi người dùng yêu cầu “sửa luôn”, “làm nhanh”, hoặc chỉ đưa một đoạn ngắn.**

### 2.1. Kế hoạch tối thiểu phải có

Trước khi sửa, trình bày cho người dùng:

- **Mục tiêu lần rà soát**: đang sửa văn phong, logic, khoa học, thống kê hay toàn diện.
- **Phạm vi**: chương/mục/bảng/đoạn/tệp nào sẽ được xử lý.
- **Các lớp kiểm tra** dự kiến, theo thứ tự.
- **Các vấn đề đã nhìn thấy sơ bộ** nếu có.
- **Mức can thiệp**:
  - L1: sửa câu chữ tối thiểu;
  - L2: biên tập học thuật và logic đoạn;
  - L3: tái cấu trúc mục/chương nhưng giữ nguyên bằng chứng;
  - L4: vấn đề khoa học cần người dùng quyết định trước khi thay đổi nội dung.
- **Các dữ kiện sẽ được khóa**: số liệu, n, %, CI, p-value, tên thang điểm, mốc theo dõi, tài liệu tham khảo, tiêu chí chọn mẫu…
- **Cách kiểm tra sau sửa**: đối chiếu số liệu, tính nhất quán, citation, thuật ngữ, kết luận.
- **Đầu ra dự kiến**: ví dụ “bản sửa + danh sách vấn đề + câu hỏi cần xác minh”.

### 2.2. Sau khi lập plan

- Nếu dữ liệu hiện có đủ: **tiếp tục thực hiện ngay** sau phần plan, không hỏi xác nhận hình thức.
- Nếu có điểm khoa học không thể suy ra an toàn: đánh dấu `[CẦN XÁC MINH]`, không tự bịa.
- Nếu tệp lớn: chia theo chương/mục và thực hiện lần lượt, nhưng vẫn giữ một plan tổng và cập nhật tiến độ ngắn gọn.

## 3. Thứ tự rà soát bắt buộc

Luôn kiểm tra từ nền tảng khoa học đến câu chữ. Không làm ngược.

### Layer A — Tính toàn vẹn dữ liệu

Kiểm tra:

- cỡ mẫu giữa các bảng và trong văn bản;
- đơn vị phân tích: bệnh nhi / người bệnh / cuộc mổ / bên tổn thương / lần khám / mẫu xét nghiệm;
- tử số, mẫu số, tỷ lệ phần trăm;
- tổng nhóm có khớp n hay không;
- missing data và mẫu số thực tế ở từng mốc;
- mean/SD so với median/IQR có dùng đúng bối cảnh;
- CI, p-value, effect size nếu có;
- mốc thời gian theo dõi;
- số liệu trong Kết quả có bị “trôi” sang Bàn luận/Kết luận thành con số khác hay không.

**Không tự sửa số liệu nếu không có căn cứ.** Nếu nghi sai, nêu rõ phép đối chiếu và gắn `[NGHI SAI SỐ LIỆU]`.

### Layer B — Logic nghiên cứu

Đối chiếu chuỗi:

`Tên đề tài → câu hỏi nghiên cứu → mục tiêu → biến số → phương pháp thu thập → phân tích → bảng kết quả → bàn luận → kết luận/khuyến nghị`

Phát hiện:

- mục tiêu không có kết quả tương ứng;
- kết quả xuất hiện nhưng không phục vụ mục tiêu;
- biến không được định nghĩa trước;
- kết luận vượt quá thiết kế nghiên cứu;
- dùng từ nhân quả trong nghiên cứu chỉ mô tả/quan sát;
- bàn luận đưa dữ liệu mới chưa có trong Kết quả;
- khuyến nghị không được dữ liệu hỗ trợ.

### Layer C — Phương pháp y khoa

Kiểm tra tính hợp lý của:

- thiết kế nghiên cứu;
- đối tượng, tiêu chuẩn chọn/loại trừ;
- địa điểm và thời gian;
- cỡ mẫu và cách chọn mẫu;
- định nghĩa biến và tiêu chí đánh giá;
- kỹ thuật/can thiệp;
- quy trình thu thập;
- xử lý số liệu;
- đạo đức nghiên cứu;
- sai số, nhiễu, thiên lệch và giới hạn.

Không tự nâng cấp thiết kế hoặc hiệu lực bằng chứng bằng câu chữ.

### Layer D — Tài liệu tham khảo và mức độ khẳng định

- Không tạo citation, DOI, tác giả, năm hoặc hướng dẫn mà không có nguồn thật.
- Không gắn nguồn cho một nhận định nếu chưa kiểm tra nguồn chứa nhận định đó.
- Phân biệt: nghiên cứu hiện tại / nghiên cứu trước / guideline / ý kiến tác giả.
- Giảm mức khẳng định khi bằng chứng không đủ: “cho thấy”, “gợi ý”, “ghi nhận”, “có xu hướng” thay vì “chứng minh”, “khẳng định” nếu không phù hợp.
- Nếu cần nguồn mới, ghi `[CẦN BỔ SUNG TÀI LIỆU]` và mô tả loại nguồn cần tìm.

### Layer E — Văn phong học thuật tự nhiên

Mục tiêu là **văn phong tốt**, không phải “giống AI viết hay không”.

Ưu tiên:

- câu trực tiếp, chủ ngữ rõ khi cần;
- đoạn văn có một ý chính và tiến triển lập luận;
- độ dài câu biến thiên tự nhiên;
- dùng thuật ngữ chuyên ngành chính xác nhưng không phô trương;
- diễn đạt có mức độ, phản ánh đúng bất định của nghiên cứu;
- chuyển ý dựa trên quan hệ logic thực sự;
- giữ giọng văn nhất quán với một bác sĩ/nghiên cứu viên Việt Nam.

Tránh:

- “Trong bối cảnh hiện nay…”, “Điều này cho thấy rằng…”, “Đáng chú ý là…”, “Có thể thấy rằng…” lặp lại máy móc;
- mở đoạn bằng câu sáo rỗng không thêm thông tin;
- chuỗi 3–5 tính từ ca ngợi;
- câu nào cũng cân đối và quá trơn tru;
- lặp lại kết quả nguyên văn trong Bàn luận;
- dùng “rất”, “vô cùng”, “đặc biệt quan trọng” khi không có cơ sở;
- liệt kê liên tiếp thay vì phân tích quan hệ;
- kết luận kiểu quảng cáo cho kỹ thuật/can thiệp;
- paraphrase làm biến đổi nghĩa thống kê hoặc y khoa.

### Layer F — Ngôn ngữ và trình bày

- thống nhất thuật ngữ, viết tắt, tên bệnh/kỹ thuật;
- lần đầu xuất hiện: tên đầy đủ + viết tắt nếu cần;
- thống nhất dấu thập phân, %, đơn vị, khoảng số;
- tiêu đề bảng và chú thích phải tự hiểu được;
- không dùng “bệnh nhân”/“người bệnh” lẫn lộn nếu repo có quy ước;
- giữ chuẩn chính tả tiếng Việt và dấu câu.

## 4. Quy tắc riêng theo chương

Đọc `references/chapter-review-guide.md` khi rà soát toàn luận văn hoặc một chương hoàn chỉnh.

Tóm tắt:

- **Đặt vấn đề**: đi từ vấn đề → khoảng trống → lý do → mục tiêu; không viết tổng quan thu nhỏ.
- **Tổng quan**: tổng hợp theo chủ đề/câu hỏi, không xếp nối từng tác giả.
- **Đối tượng & phương pháp**: đủ để người khác hiểu và lặp lại nghiên cứu; định nghĩa biến rõ.
- **Kết quả**: mô tả dữ liệu, hạn chế diễn giải nguyên nhân.
- **Bàn luận**: trả lời “kết quả có nghĩa gì, so với ai, vì sao, giới hạn gì”.
- **Kết luận**: trả lời đúng mục tiêu, không đưa số liệu/chủ đề mới.
- **Khuyến nghị**: chỉ đề xuất điều được dữ liệu và bối cảnh hỗ trợ.

## 5. Chế độ sửa

### L1 — Proofread

Chỉ sửa:
- lỗi chính tả;
- ngữ pháp;
- dấu câu;
- từ lặp rõ ràng;
- câu khó hiểu nhỏ.

Không đổi cấu trúc lập luận.

### L2 — Academic edit (mặc định)

Sửa:
- L1;
- logic câu/đoạn;
- từ nối;
- mức độ khẳng định;
- văn phong tự nhiên;
- thuật ngữ khoa học.

Giữ cấu trúc lớn và toàn bộ dữ liệu.

### L3 — Structural rewrite

Được phép:
- chuyển thứ tự đoạn;
- tách/gộp đoạn;
- viết lại mạnh;
- tái tổ chức tiểu mục.

Nhưng phải:
- giữ nguyên ý khoa học có căn cứ;
- báo rõ thay đổi cấu trúc;
- không tự thêm bằng chứng.

### L4 — Scientific issue

Khi gặp vấn đề có thể làm thay đổi kết luận khoa học:

- không tự “sửa cho hợp lý”;
- ghi vấn đề;
- chỉ ra ảnh hưởng;
- đề xuất phương án;
- đánh dấu nội dung cần người dùng quyết định/xác minh.

## 6. Quy trình thực hiện chuẩn

### Bước 0 — Đọc bối cảnh repo

Trước khi sửa:

1. đọc `AGENTS.md` gần nhất;
2. tìm README/quy ước luận văn;
3. xác định file nguồn chính;
4. tìm các file biến số, bảng số liệu, tài liệu tham khảo, protocol nếu có;
5. không giả định file đang mở là nguồn duy nhất.

### Bước 1 — Lập plan cho người dùng

Dùng `templates/review-plan.md` làm khung. Plan phải đủ cụ thể để người dùng hiểu agent sắp làm gì và chỗ nào có nguy cơ ảnh hưởng khoa học.

### Bước 2 — Chụp trạng thái trước sửa

Ghi lại tối thiểu:

- file/mục sẽ sửa;
- số liệu khóa;
- thuật ngữ khóa;
- các câu kết luận chính;
- citation liên quan.

Có thể dùng một file tạm hoặc ghi trong phản hồi nếu repo không cho phép tạo file phụ.

### Bước 3 — Rà soát khoa học trước

Chạy Layer A → D.

Không bắt đầu “làm mượt văn phong” trước khi phát hiện mâu thuẫn dữ liệu/logic lớn.

### Bước 4 — Biên tập văn phong

Chạy Layer E → F.

Viết lại theo đoạn, không thay từng từ máy móc.

### Bước 5 — Tự kiểm tra sau sửa

Bắt buộc đối chiếu:

- tất cả con số trước/sau;
- mục tiêu nghiên cứu;
- tên bảng/hình;
- citation;
- thuật ngữ;
- mức độ khẳng định;
- kết luận có vượt dữ liệu hay không.

### Bước 6 — Báo cáo thay đổi

Sau mỗi đợt sửa, trả về ngắn gọn:

1. **Đã sửa gì**.
2. **Vấn đề khoa học phát hiện**.
3. **Điểm chưa tự quyết định** `[CẦN XÁC MINH]`.
4. **Kiểm tra đã chạy**.
5. **Mục tiếp theo nên xử lý**.

## 7. Nguyên tắc “không bịa”

Tuyệt đối không:

- tạo số liệu để làm bảng đẹp hơn;
- đổi mẫu số để tỷ lệ khớp;
- suy ra p-value;
- tạo follow-up chưa có;
- thêm biến chứng/tái phát không có dữ liệu;
- bịa citation;
- viết “phù hợp với nghiên cứu X” khi chưa có nghiên cứu X;
- biến association thành causation;
- che missing data bằng câu chữ;
- tự đặt tiêu chí thành công sau khi đã biết kết quả.

Khi thiếu thông tin, dùng nhãn:

- `[CẦN XÁC MINH]`
- `[NGHI SAI SỐ LIỆU]`
- `[CẦN BỔ SUNG TÀI LIỆU]`
- `[CẦN QUYẾT ĐỊNH PHƯƠNG PHÁP]`

## 8. Quy tắc bảo toàn số liệu khi viết lại

Khi sửa đoạn chứa số liệu:

1. tách các “fact tokens”: n, %, mean, SD, median, IQR, CI, p, thời gian, nhóm;
2. giữ nguyên các token này trừ khi nguồn dữ liệu xác nhận cần sửa;
3. chỉ thay đổi cú pháp bao quanh;
4. đọc lại câu mới để bảo đảm mẫu số và đơn vị phân tích vẫn đúng.

Ví dụ:

Sai: “Tỷ lệ tái phát thấp, chỉ 5% trong toàn bộ 45 bên.” khi thực tế 2/40 có dữ liệu và 5 bên thiếu follow-up.

Đúng hơn: “Tại mốc 1 tháng, ghi nhận tái phát ở 2/40 bên có dữ liệu theo dõi (5,0%); 5 bên chưa có dữ liệu tại mốc này.”

## 9. Văn phong Bàn luận

Mỗi đơn vị lập luận nên ưu tiên cấu trúc linh hoạt sau, không biến thành khuôn bắt buộc:

`Kết quả chính → diễn giải → so sánh bằng chứng → lý giải hợp lý → ý nghĩa/giới hạn`

Không cần đủ 5 thành phần trong mọi đoạn.

Đặc biệt:

- không lặp toàn bộ số liệu của bảng;
- khi so sánh nghiên cứu, ưu tiên giải thích khác biệt về quần thể, kỹ thuật, định nghĩa outcome, follow-up và cỡ mẫu;
- không “sáng tác cơ chế” nếu tài liệu không hỗ trợ;
- thừa nhận giới hạn ngắn gọn và đúng chỗ.

## 10. Không tối ưu để né phát hiện AI

Nếu người dùng yêu cầu “viết như người thật”, hiểu là:

- tự nhiên;
- có logic chuyên môn;
- ít sáo ngữ;
- đúng giọng học thuật;
- không máy móc.

Không chủ động thao túng câu chữ nhằm vượt qua AI detector, plagiarism detector hoặc che giấu nguồn gốc nội dung. Tập trung vào chất lượng học thuật và trách nhiệm tác giả.

## 11. Quy tắc chỉnh file trong repo

Khi có quyền sửa file:

- ưu tiên patch nhỏ, có thể review;
- không rewrite toàn file nếu chỉ cần sửa một mục;
- không đổi định dạng file ngoài phạm vi;
- không xoá comment/note nghiên cứu nếu chưa hiểu mục đích;
- giữ UTF-8;
- không commit nếu người dùng/repo chưa cho phép;
- nếu repo có workflow/roadmap/task convention thì tuân thủ trước.

Nếu sửa nhiều file, nêu rõ dependency giữa các file trong plan.

## 12. Definition of Done

Một đợt rà soát chỉ được coi là xong khi:

- [ ] Đã có plan trước khi sửa.
- [ ] Phạm vi sửa được nêu rõ.
- [ ] Không thay đổi số liệu ngoài ý thức.
- [ ] Mục tiêu–phương pháp–kết quả–kết luận nhất quán trong phạm vi đã rà.
- [ ] Không tạo citation giả.
- [ ] Các điểm không chắc chắn được gắn nhãn.
- [ ] Văn phong tự nhiên, rõ, không sáo ngữ AI lặp lại.
- [ ] Đã tự kiểm tra số liệu và thuật ngữ sau sửa.
- [ ] Có báo cáo thay đổi và vấn đề còn lại.

## 13. Khi nào đọc tài liệu kèm theo

- Đọc `references/chapter-review-guide.md` khi làm theo chương hoặc toàn luận văn.
- Đọc `references/natural-vietnamese-medical-style.md` khi yêu cầu chính là văn phong/viết lại.
- Đọc `references/scientific-integrity-checklist.md` khi sửa Kết quả, Bàn luận, Kết luận hoặc khi có số liệu/citation.
- Dùng `templates/review-plan.md` cho mọi tác vụ sửa/viết lại.
