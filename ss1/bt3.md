# PHÂN TÍCH BÀI KHUNG GIỜ ĐẶT HÀNG

## 1. Phân tích đầu vào và đầu ra

### Hàm parse_hour(text)

- Đầu vào: `text` là một chuỗi thời gian, ví dụ `"20:15"`.
- Đầu ra:
  - Nếu thời gian đúng thì trả về giờ dưới dạng số nguyên. Ví dụ `"09:05"` trả về `9`.
  - Nếu sai thì trả về `None`.
- Hàm xử lý được cả trường hợp có khoảng trắng thừa như `" 09:05 "`.

Một số chuỗi không hợp lệ: `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"` và chuỗi rỗng.

### Hàm count_by_hour(times)

- Đầu vào: `times` là danh sách các chuỗi thời gian.
- Đầu ra: trả về 2 giá trị:
  - Một list gồm 24 số, mỗi vị trí là số đơn của một giờ.
  - Số dòng thời gian không hợp lệ.
- Nếu danh sách rỗng thì 24 ô đều bằng 0 và số dòng lỗi bằng 0.

### Hàm peak_hour_message(times)

- Đầu vào: danh sách thời gian đặt hàng.
- Đầu ra: một câu thông báo giờ có nhiều đơn nhất, số đơn và số dòng lỗi.
- Nếu không có thời gian hợp lệ thì thông báo chưa có đơn hàng hợp lệ.
- Nếu hai giờ có số đơn bằng nhau thì lấy giờ sớm hơn.

## 2. Cách làm

Em sử dụng một list có 24 phần tử, ban đầu tất cả đều bằng 0.

Mỗi vị trí trong list tương ứng với một giờ:
- Vị trí 0 là giờ 00.
- Vị trí 8 là giờ 08.
- Vị trí 20 là giờ 20.

Khi đọc được một thời gian hợp lệ, chương trình tăng số đếm ở vị trí tương ứng lên 1. Nếu thời gian sai thì tăng biến đếm lỗi lên 1.

Cách này không cần lưu lại từng đơn hàng vì mình chỉ cần biết mỗi giờ có bao nhiêu đơn. Dù danh sách có nhiều đơn thì list đếm vẫn chỉ có 24 phần tử.

### Các ô có số đếm khác 0

Với danh sách chạy thử chính, kết quả là:

| Giờ | Số đơn |
|---|---:|
| 9 | 1 |
| 13 | 1 |
| 20 | 3 |
| 21 | 1 |

Các giờ còn lại có số đơn bằng 0. Có 3 dòng lỗi là `"24:10"`, `"07:60"` và `"9:05"`.

## 3. Các bước kiểm tra trong parse_hour

1. Dùng `strip()` để bỏ khoảng trắng ở hai đầu.
2. Kiểm tra chuỗi có đủ 5 ký tự không.
3. Kiểm tra ký tự ở giữa có phải dấu `:` không.
4. Kiểm tra phần giờ và phút có phải chữ số không.
5. Chuyển giờ và phút sang kiểu số nguyên.
6. Kiểm tra giờ từ 0 đến 23.
7. Kiểm tra phút từ 0 đến 59.
8. Nếu đúng hết thì trả về giờ, nếu sai thì trả về `None`.

Cần kiểm tra định dạng trước khi dùng `int()` vì nếu chuỗi chứa chữ hoặc sai định dạng thì `int()` có thể gây lỗi và làm chương trình dừng.

## 4. Mã giả hàm peak_hour_message

```text
Nhận danh sách thời gian
Gọi count_by_hour để lấy list đếm và số dòng lỗi

Đặt số đơn lớn nhất ban đầu bằng 0
Đặt giờ cao điểm ban đầu là chưa có

Duyệt các giờ từ 0 đến 23:
    Nếu số đơn của giờ hiện tại lớn hơn số đơn lớn nhất:
        Cập nhật số đơn lớn nhất
        Lưu lại giờ hiện tại

Nếu không tìm được giờ nào có đơn:
    Trả về thông báo chưa có đơn hợp lệ

Ngược lại:
    Trả về thông báo giờ cao điểm và số dòng lỗi
```

Chương trình duyệt giờ từ nhỏ đến lớn và dùng dấu `>` để so sánh. Vì vậy nếu hai giờ có số đơn bằng nhau thì giờ được gặp trước sẽ được giữ lại, tức là giờ sớm hơn.

## 5. Nếu muốn tìm giờ vắng nhất

Có thể làm thêm một vòng lặp qua 24 ô đếm để tìm giờ có ít đơn nhất.

Chỉ xét những giờ có số đơn lớn hơn 0, vì đề bài yêu cầu giờ vắng nhất trong các giờ có đơn. Nếu có nhiều giờ bằng nhau thì cũng có thể lấy giờ sớm hơn bằng cách duyệt từ 0 đến 23 và chỉ cập nhật khi số đơn nhỏ hơn.

Độ phức tạp không thay đổi vì chỉ duyệt thêm 24 ô, mà 24 là số cố định.

## 6. Độ phức tạp

Gọi `n` là số dòng thời gian trong danh sách.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

Giải thích:
- `parse_hour` kiểm tra một chuỗi có độ dài cố định nên là O(1).
- `count_by_hour` duyệt danh sách một lần nên là O(n).
- `peak_hour_message` gọi hàm đếm và duyệt thêm 24 ô nên vẫn là O(n).
- Bộ nhớ phụ là O(1) vì chỉ dùng list 24 phần tử và một vài biến, không tăng theo số đơn.

Nếu lưu tất cả giờ vào một list rồi sắp xếp thì cần O(n) bộ nhớ và O(n log n) thời gian. Cách 24 ô đếm chỉ cần O(1) bộ nhớ và O(n) thời gian nên phù hợp hơn với danh sách có hàng trăm nghìn đơn.
