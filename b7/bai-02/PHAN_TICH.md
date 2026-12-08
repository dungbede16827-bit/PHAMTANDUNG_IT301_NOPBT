# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / biên |
|---|---|---|---|
| Xem sơ đồ | Không có | Sơ đồ từng hàng và `Còn trống a/n ghế` | Không có dữ liệu nhập |
| Đặt ghế | Tên như `C5` hoặc `c5` | Cập nhật ô thành `X`; in `Đã đặt ghế C5.` | `5B`, `CC5`, rỗng: `Lỗi: Ghế không hợp lệ`; `F1`, `A11`, `A0`: `Lỗi: Ghế ngoài phòng chiếu`; ghế đã đặt: `Lỗi: Ghế C5 đã có người đặt` |
| Hủy ghế | Tên ghế | Cập nhật ô thành `.`; in `Đã hủy ghế C5.` | Tên sai / ngoài phòng như trên; ghế đang trống: `Lỗi: Ghế C5 chưa được đặt` |
| Tìm ghế cùng nhau | Số nguyên k từ 1 đến 10 | Khối trống đầu tiên theo thứ tự hàng, ghế; ví dụ `Gợi ý: A5 đến A7` | K ngoài 1–10 hoặc không phải số nguyên: `Lỗi: Số người phải là số nguyên từ 1 đến 10`; không có khối: `Không còn đủ ghế liền nhau.` Khối có thể dài đúng cả hàng hoặc kết thúc ở ghế cuối; không nối qua hai hàng |
| Thoát | Lựa chọn `5` | `Chúc quý khách xem phim vui vẻ!`, kết thúc vòng lặp | Lựa chọn menu ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Phòng mẫu có 5 hàng × 10 ghế; ban đầu đã đặt `A3`, `A4`, `C5`, `C6`, `C7`, `E1`, nên còn 44/50 ghế.

## 2. Luồng chương trình

```text
tạo phòng mẫu (các hàng độc lập)
lặp:
    in menu, đọc lựa chọn
    nếu 1: in sơ đồ và số ghế trống
    nếu 2: đọc tên ghế, gọi book, in kết quả hoặc lỗi
    nếu 3: đọc tên ghế, gọi cancel, in kết quả hoặc lỗi
    nếu 4: đọc k; xác thực số nguyên và miền 1..10
           gọi find_block; in khối đầu tiên hoặc thông báo không đủ
    nếu 5: in lời chào và kết thúc
    trường hợp khác: in thông báo lựa chọn không hợp lệ rồi lặp tiếp
```

Các hàm nghiệp vụ chỉ nhận dữ liệu qua tham số và trả kết quả hoặc ném `ValueError`; chúng không đọc bàn phím hay in ra màn hình.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng `is`

Với cách nhân list, hai vị trí hàng cùng trỏ đến một list hàng:

```text
bad = [["."] * 3] * 2
bad ──> [ ──┬──> [".", ".", "."]
            └──> [".", ".", "."]  (cùng một đối tượng)
bad[0] is bad[1]  # True
```

Sửa `bad[0][1]` cũng làm thay đổi `bad[1][1]`. Cách dùng trong `make_hall` tạo riêng list mỗi hàng:

```text
hall = [["."] * 3 for _ in range(2)]
hall ──> [ ──> [".", ".", "."]  (hàng 0)
          └──> [".", ".", "."]  (hàng 1)
hall[0] is hall[1]  # False
```

Do đó đặt một ô ở hàng A không làm thay đổi các hàng khác.

## 4. Công thức chỉ số và Big-O

Tên ghế gồm một chữ hàng và số ghế bắt đầu từ 1. Chuẩn hóa chữ thành chữ hoa, sau đó:

```text
hàng_index = ord(chữ_hàng) - ord("A")
ghế_index = số_ghế - 1
```

Ví dụ `C5` → `(ord('C') - ord('A'), 5 - 1)` → `(2, 4)`, tức `hall[2][4]`.

| Thao tác | Big-O theo R hàng, C ghế mỗi hàng | Lý do |
|---|---|---|
| Đặt / hủy một ghế | O(1) | Chuyển tên ghế và truy cập trực tiếp `hall[r][c]` |
| Đếm ghế trống | O(R × C) | Duyệt mọi ô để đếm trạng thái `.` |
| Tìm khối k ghế | O(R × C) thời gian, O(1) bộ nhớ phụ | Mỗi hàng được quét một lượt, theo thứ tự hàng trước rồi từ trái sang phải; dừng khi gặp khối đầu tiên |
