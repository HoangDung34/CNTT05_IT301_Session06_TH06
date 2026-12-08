# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá | `text` (str) | `Đã thêm phiên <len>.` | `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| 2. Xem k phiên | `k` (str -> int) | `<danh_sách_giá>`<br>`Trung bình <k> phiên: <giá>` | `Lỗi: Số phiên phải là số nguyên dương` |
| 3. Mua bán tốt nhất | Danh sách `prices` từ mảng | `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.` | `Không có cách mua bán nào có lãi.` |
| 4. Đo hiệu năng | Chọn menu `4` | Bảng hiệu năng chứa `n`, `ms`, `byte` và hệ số `(x...)` | Không có bẫy nhập liệu |
| 5. Thoát | Chọn menu `5` | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` | Nhập khác 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách giá ban đầu bằng `make_prices()`.
2. Vòng lặp `while True`:
   - Gọi `show_menu()`, nhận lựa chọn từ người dùng (`choice`).
   - `choice == '1'`: Nhập chuỗi giá -> Gọi `add_price()`. Nếu lỗi `ValueError` -> In `Lỗi: <thông báo>`. Thành công -> In `Đã thêm phiên...`.
   - `choice == '2'`: Nhập `k` -> Ép kiểu `int`. Nếu k _< 0 hoặc lỗi -> In `Lỗi: Số phiên phải là số nguyên dương`. Hợp lệ -> Gọi `recent_average()`, định dạng tiền tệ và in kết quả.
   - `choice == '3'`: Gọi `best_trade(prices)`. Nếu trả về `None` -> In không có lãi. Trả về bộ (mua, bán, lãi) -> Định dạng và in.
   - `choice == '4'`: Gọi `benchmark(SIZES, number=1)` -> In bảng đo hiệu năng kèm tỷ lệ tăng.
   - `choice == '5'`: In lời chào kết thúc và ngắt vòng lặp (`break`).
   - Lựa chọn khác: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | nx(n-1)/2 | O(n^2) | ~125 tỷ phép toán (~giây/phút) |
| Một lượt | n - 1 | O(n) | ~500.000 phép toán (< 0.1 giây) |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | 1 (97.500) | None |
| 2 | 98.200 | 1 (97.500) | (1, 2, 700) |
| 3 | 96.800 | 3 (96.800) | (1, 2, 700) |
| 4 | 95.400 | 4 (95.400) | (1, 2, 700) |
| 5 | 99.100 | 4 (95.400) | (4, 5, 3.700) |
| 6 | 101.300 | 4 (95.400) | (4, 6, 5.900) |
| 7 | 100.200 | 4 (95.400) | (4, 6, 5.900) |
| 8 | 102.800 | 4 (95.400) | (4, 8, 7.400) |
| 9 | 101.900 | 4 (95.400) | (4, 8, 7.400) |
| 10 | 103.500 | 4 (95.400) | (4, 10, 8.100) |

## 4. Số đo trên máy của bạn

Phiên bản Python: 3.14

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 3.74 | 444.376 |
| 100.000 | 7.56 (x2.0) | 800.984 |
| 200.000 | 14.96 (x2.0) | 1.624.056 |

Ghi chú: `sys.getsizeof` của mảng `list` chỉ đo bộ nhớ mảng chứa các con trỏ tham chiếu, không tính kích thước bộ nhớ từng đối tượng số nguyên (`int`) lưu rải rác trên heap.