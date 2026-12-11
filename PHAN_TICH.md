# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (chuỗi số nguyên), lãi suất (chuỗi số `0..20`, tối đa 2 số lẻ) | `Đã lưu: gửi <tiền>, lãi <rate>%/năm.` | Chưa nhập ở CN 2-4: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; sai tiền/lãi: `Lỗi: <thông báo>` |
| 2. Số dư sau n tháng | Số tháng (chuỗi số nguyên `1..600`) | `Sau <n> tháng: <số dư>` | Sai số tháng: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3. Số tháng để đạt mục tiêu | Số tiền mục tiêu (chuỗi số nguyên dương) | `Cần <k> tháng để đạt <mục tiêu>.` | Đã đạt sẵn: `0 tháng` (`Cần 0 tháng để đạt <mục tiêu>.`); lãi tháng = 0: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; > 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`; nhập sai: `Lỗi: Số tiền mục tiêu phải là số nguyên dương` |
| 4. Bảng số dư cuối mỗi năm | Số năm (chuỗi số nguyên `1..50`) | Mỗi năm 1 dòng: `Năm <i>: <số dư>` | Sai số năm: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| 5. Thoát / Menu sai | Lựa chọn `1-5` hoặc khác | Thoát: `Cảm ơn quý khách. Hẹn gặp lại!` | Menu sai: `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

- Khởi tạo trạng thái tài khoản (`account = None`) và lặp menu từ 1 đến 5.
- Ở chức năng 1, gọi `parse_money` và `parse_rate`; nếu ổn thì lưu `(principal, rate_bp)`.
- Chức năng 2, 3, 4 kiểm tra đã có `account` chưa, kiểm tra đầu vào, gọi hàm đệ quy tương ứng trong `tiet_kiem.py` rồi in kết quả hoặc bắt `ValueError` để in lỗi.
- Chức năng 5 in lời chào và kết thúc vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | `months == 0` -> trả `principal` | Tính số dư `months - 1` rồi cộng thêm lãi của tháng đó | `months` giảm dần 1 sau mỗi bước nên chắc chắn chạm `0` |
| months_to_reach | `principal >= target` -> trả `months` | Tăng số dư thêm lãi tháng rồi gọi tiếp với `months + 1` | Kiểm tra `monthly_interest == 0` để chặn đệ quy vô hạn khi lãi tháng bằng 0, và chặn ở `MAX_MONTHS` |
| yearly_table | `years == 0` -> trả `[]` | Lấy số dư sau 12 tháng ghép với `yearly_table` của `years - 1` năm còn lại | `years` giảm dần về `0` |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):
(Ghi chú: phần này thuộc bài 1 trước đó — nếu đề bài 2 yêu cầu minh họa chuỗi lời gọi của `balance_after(100000000, 650, 3)` thì viết theo từng bước giảm `months` từ `3 -> 2 -> 1 -> 0` rồi quay lui cộng lãi.)

## 4. Tầng gọi tối đa của months_to_reach và mốc 600 tháng

`months_to_reach` có thể đi tối đa `MAX_MONTHS` (`600`) bước đệ quy (tức khoảng `600` tầng gọi). Giới hạn này giữ độ sâu gọi nằm gọn dưới ngưỡng đệ quy mặc định của Python (thường khoảng `1.000` tầng) và báo lỗi rõ ràng thay vì chạy quá sâu gây `RecursionError`.