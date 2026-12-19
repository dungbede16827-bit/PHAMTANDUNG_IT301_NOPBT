# Phân tích lỗi: danh bạ tài xế

## 1. Chạy tay hàm băm hiện tại

Hàm cũ cộng `ord(ch)` và trả `h % 8`:

| Ký tự | h của `TX1001` | h của `TX1010` |
|---|---:|---:|
| T | 84 | 84 |
| X | 172 | 172 |
| 1 | 221 | 221 |
| 0 | 269 | 269 |
| 0 / 1 | 317 | 318 |
| 1 / 0 | 366 | 366 |

Cả hai có cùng tổng vì phần chữ số đều gồm hai chữ số `1` và hai chữ số `0`; phép cộng không phụ thuộc thứ tự. Chỉ số của cả hai là `366 % 8 = 6`.

## 2. Khoảng giá trị của h và số ô tối đa

Với `TX` và 5 chữ số ASCII, tổng nhỏ nhất là `ord('T') + ord('X') + 5*ord('0') = 412`; lớn nhất là `457` (năm chữ số `9`). Do đó `h` chỉ từ 412 đến 457. Chia dư cho 8 chỉ có thể tạo chỉ số 0–7, nên bảng 32.768 ô nhiều nhất chỉ dùng 8 ô.

## 3. Dòng làm các ô phía sau bị rỗng

Dòng `return h % 8` cố định chỉ số trong 0–7. Cần cập nhật `h` theo đặc tả trong vòng lặp (`h = h * 31 + ord(ch)`) và trả `h % self._capacity` để dùng đúng kích thước bảng hiện tại.

## 4. Chạy tay hàm băm đúng trên bảng 16 ô

Ghi `h % 16` sau mỗi ký tự khi cập nhật `h = h * 31 + ord(ch)`:

| Mã | T | X | 1 | 0 | 0 / 1 | 1 / 0 | Chỉ số cuối |
|---|---:|---:|---:|---:|---:|---:|---:|
| TX1001 | 4 | 4 | 13 | 3 | 13 | 4 | 4 |
| TX1010 | 4 | 4 | 13 | 3 | 14 | 2 | 2 |

Hai mã không còn chung ô.

## 5. Ô dài nhất với 20.000 tài xế

Đo với các mã `TX00000` đến `TX19999` và bảng 32.768 ô:

| Hàm băm | Ô đang dùng | Ô dài nhất | So sánh trung bình khi tra mã có trong bảng |
|---|---:|---:|---:|
| Hàm cũ (`sum`, `% 8`) | 8 | 2.506 cặp | 1.250,5031 cặp |
| Hàm sửa (đa thức, `% 32768`) | 7.982 | 7 cặp | 2,2437 cặp |

Trung bình ở cột cuối tính số phép so sánh thành công trong chaining: mỗi ô có `n` cặp đóng góp `n*(n+1)/2`, chia tổng cho 20.000 mã. Với mã không tồn tại, trung bình phải so sánh toàn bộ ô được băm tới: lần lượt 2.500 cặp (cũ) và khoảng 2,5056 cặp (đã sửa).

## 6. Tính đúng hay tốc độ

`put` và `get` đều chọn ô bằng cùng một hàm băm rồi so sánh mã đầy đủ trong ô. Vì vậy, kể cả khi nhiều mã va chạm, cặp vẫn được thêm và tìm đúng; chỉ số sai lệch làm các chuỗi dài, khiến thao tác chậm. Lỗi này chủ yếu ảnh hưởng hiệu năng, không làm sai kết quả tra cứu.

## 7. Tăng bảng lên 32 ô nhưng vẫn lấy dư cho 8

Các chỉ số vẫn chỉ từ 0 đến 7. Mười sáu ô mới (16–31) và các ô 8–15 không bao giờ được dùng; dung lượng bảng tăng nhưng hiệu năng không cải thiện.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Bảng 16 ô; thêm `TX1001` → `An` và `TX1010` → `Bình` (hoán vị thứ tự chữ số) | Chỉ số lần lượt 4 và 2; tra mỗi mã trả đúng tên | Đạt |
| Bảng 16 ô; thêm `TX1009` → `Chi` | `TX1009` có chỉ số 12 (lớn hơn 8), tra trả `Chi` | Đạt |
| Bảng 16 ô không có `TX9999` | `get("TX9999", "không có")` trả `không có` | Đạt |
| Bảng 16 ô; thêm `TX1001` → `An`, sau đó thêm lại `TX1001` → `An (ca tối)` | Tra `TX1001` trả `An (ca tối)` và kích thước vẫn là 1 | Đạt |
