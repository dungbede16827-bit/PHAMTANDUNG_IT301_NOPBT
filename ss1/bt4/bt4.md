
# PHÂN TÍCH BÀI 11: GIẢM GIÁ HÀNG LOẠT

## 1. Phân tích Input/Output

### Hàm discounted_price(price, percent)

- Input:
  - price: số nguyên, giá sản phẩm
  - percent: số nguyên, phần trăm giảm
- Output: số nguyên, giá sau giảm
- Nếu percent nhỏ hơn 1 hoặc lớn hơn 90 thì báo ValueError
- Giá sau giảm không được thấp hơn 1000 đồng

### Hàm apply_discount_in_place(prices, percent)

- Input:
  - prices: list số nguyên
  - percent: số nguyên
- Output: None
- Hàm sửa trực tiếp giá trong list ban đầu
- Nếu phần trăm không hợp lệ thì báo lỗi và không sửa list

### Hàm discounted_copy(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: số nguyên.
- Output: một list mới chứa giá sau giảm.
- List ban đầu không bị thay đổi.
- Nếu list rỗng thì trả về list rỗng.

### Hàm total_after_discount(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: số nguyên.
- Output: số nguyên là tổng giá sau giảm.
- Không tạo list mới.
- Nếu list rỗng thì kết quả bằng 0.

## 2. Công thức tính giá

Giá sau giảm:

price * (100 - percent) / 100

Để làm tròn xuống đến hàng nghìn, dùng phép chia nguyên:

gia_moi = (price * (100 - percent) // 100000) * 1000

Sau đó kiểm tra giá sàn:

gia_moi = max(1000, gia_moi)

Ví dụ giảm 15%:

- 259000 * 85 / 100 = 220150
  Làm tròn xuống được 220000
- 99000 * 85 / 100 = 84150
  Làm tròn xuống được 84000
- 1500 * 85 / 100 = 1275
  Làm tròn xuống được 1000

## 3. Phân tích bộ nhớ

### Hàm apply_discount_in_place

Trước khi chạy:
prices -> [259000, 99000, 1490000, 1500]
Sau khi chạy:
prices -> [220000, 84000, 1266000, 1000]
Có 1 list trong bộ nhớ. Hàm sửa trực tiếp list cũ.

### Hàm discounted_copy

Sau khi chạy:
prices -> [259000, 99000, 1490000, 1500]
result -> [220000, 84000, 1266000, 1000]
Có 2 list trong bộ nhớ. List gốc được giữ nguyên, result là list mới.

### Hàm total_after_discount

prices -> [259000, 99000, 1490000, 1500]
total = 1571000
Chỉ có 1 list và một biến tổng. Không tạo list mới.

## 4. Kiểm tra phần trăm

Hàm discounted_price kiểm tra percent ở đầu hàm
Trong discounted_copy với 200000 sản phẩm, việc kiểm tra percent bên trong discounted_price chạy 200000 lần
Việc kiểm tra này không làm thay đổi Big-O vì mỗi lần kiểm tra chỉ mất thời gian O(1)
Hàm apply_discount_in_place kiểm tra percent trước vòng lặp. Vì vậy nếu percent sai, chương trình báo lỗi trước khi sửa bất kỳ phần tử nào. List không bị giảm giá một nửa

## 5. Độ phức tạp

Gọi n là số sản phẩm.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

Với 200000 sản phẩm:

- discounted_copy tạo thêm 200000 phần tử.
- apply_discount_in_place không tạo list mới.
- total_after_discount chỉ dùng một biến tổng




