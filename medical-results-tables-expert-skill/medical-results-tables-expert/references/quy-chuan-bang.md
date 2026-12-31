# Quy chuẩn bảng kết quả

Áp dụng cho bảng Markdown trong `analysis/outputs/<data_version>/`. Layout in thuộc `bo-cuc-luan-van`; file này không tạo hệ layout thứ hai.

## Tiêu đề

- Dòng đầu file: `Bảng 3.x. …` — đoạn caption, **không** phải heading `#`.
- Tiêu đề tự hiểu được: kết cục hoặc đặc điểm, quần thể, thời điểm.
- Không nhét chữ SIM vào tiêu đề. Nhãn SIM nằm ở chú thích khi profile SIM.

## Thân bảng

- Bảng pipe Markdown.
- Mỗi tỷ lệ có mẫu số: cột `n/N` hoặc câu mẫu số ngay dưới bảng.
- Tầng dùng n tầng, không dùng N toàn mẫu khi đang nói trong tầng.
- Định lượng: một kiểu tóm tắt cho mỗi chuỗi. Ghi vì sao TB ± ĐLC hay trung vị, kèm tên hình phân phối khi có.
- Làm tròn một chữ số thập phân, nửa lên (`ROUND_HALF_UP`). Không dùng làm tròn nửa về số chẵn của Python.
- Dấu phẩy thập phân. Dấu gạch ngang `—` khi không áp dụng.

## Khoảng tin cậy trên đề tài một nhóm mô tả

- Chỉ KTC 95% cho **một** tỷ lệ hoặc **một** trung vị.
- Tỷ lệ n nhỏ: phương pháp Wilson; ghi tên phương pháp ở chú thích.
- Trung vị: khoảng nhị thức theo thống kê thứ tự; ghi tên ở chú thích.
- Không gắn KTC lên hàng tầng để so sánh tầng.
- Không có p-value, không mức ý nghĩa.

## Chú thích

Mỗi bảng kết thúc bằng chú thích gồm:

- Nguồn dữ liệu và `data_version`.
- Profile SIM: câu SIM / mô phỏng; n không phải cỡ mẫu nghiên cứu; không dùng để kết luận.
- Không kiểm định so sánh, không p-value khi cổng đề tài cấm.
- Tên phương pháp KTC nếu bảng có KTC.

## Nhận xét

- 2–4 câu, dùng token `{{VALUE:}}` / `{{TABLE:}}`.
- Không chép cả bảng.
- Không suy diễn nhân quả.
- Không gõ số tay.

## Hình phân phối

Mỗi chuỗi định lượng dùng để chọn TB ± ĐLC hay trung vị phải có `hinh-phan-bo-*.png` trong cùng bundle. Không tạo kho kết quả thứ hai.
