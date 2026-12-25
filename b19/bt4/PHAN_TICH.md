# Phân tích lỗi sắp xếp chuyến

## 1. Lỗi ở `by_price` cũ

Hàm cũ dùng khóa `t[2]` (giá):

| Chuyến | Khóa giá |
|---|---:|
| FT105 | 290 |
| FT103 | 250 |
| FT102 | 310 |
| FT108 | 290 |
| FT101 | 250 |
| FT110 | 275 |

Kết quả là FT103, FT101, FT110, FT105, FT108, FT102. FT103 đứng trước FT101 vì hai chuyến đều giá 250 nên khóa bằng nhau; `sort` ổn định giữ thứ tự đầu vào. Thứ tự đầu vào đang là thứ tự mở bán (FT103 trước FT101), không phải giờ khởi hành. Muốn giờ sớm trước phải thêm giờ vào khóa.

Dòng `trips.sort(key=lambda t: t[2])` đã làm thay đổi list gốc tại chỗ. Hàm trả lại chính list đó nên nhìn như đã trả về list được xếp, nhưng list `trips` bên ngoài cũng đã bị đổi. Vì vậy dòng in cuối không còn thứ tự mở bán.

Nếu viết `return trips.sort(key=...)`, kết quả hàm là `None`, vì `list.sort()` xếp tại chỗ và trả `None`. Dòng in đầu gọi `codes(None)`, khi duyệt `None` sẽ báo `TypeError: 'NoneType' object is not iterable`.

## 2. Lỗi ở `by_rating` cũ

Khóa cũ là `(điểm, giá)` và `reverse=True` đảo giảm dần cả hai thành phần:

| Chuyến | Khóa cũ `(điểm, giá)` |
|---|---|
| FT105 | (4.6, 290) |
| FT103 | (4.6, 250) |
| FT102 | (4.8, 310) |
| FT108 | (4.9, 290) |
| FT101 | (4.8, 250) |
| FT110 | (4.6, 275) |

Thứ tự sau khi đảo là FT108, FT102, FT101, FT105, FT110, FT103. Trong nhóm 4.8, giá 310 đứng trước 250; trong nhóm 4.6, 290 đứng trước 275 rồi 250. Các nhóm cùng điểm bị sắp giá giảm dần, trái yêu cầu giá thấp trước.

Khóa đúng:

- Giá thấp đến cao: `(t[2], t[1])` — giá tăng, cùng giá giờ tăng.
- Đánh giá cao nhất: `(-t[3], t[2])` — điểm giảm nhờ đổi dấu, cùng điểm giá tăng.

Khóa đánh giá không cần `reverse=True`, vì chỉ điểm cần giảm đã được đổi dấu; giá vẫn tăng theo chiều mặc định. Nếu dùng `reverse=True` thì giá phụ cũng bị đảo thành giá cao trước.

## 3. Có thể dùng hai lượt `sorted`

Do `sorted` ổn định, sắp tiêu chí phụ trước rồi tiêu chí chính sau cũng được:

```python
def by_rating_two_passes(trips):
    by_price_first = sorted(trips, key=lambda t: t[2])
    return sorted(by_price_first, key=lambda t: t[3], reverse=True)
```

Lượt đầu đưa giá thấp trước; lượt sau đưa điểm cao trước và giữ thứ tự giá trong nhóm cùng điểm. Khi chạy với sáu chuyến mẫu, kết quả là `FT108, FT101, FT102, FT103, FT110, FT105`, trùng với khóa tuple `(-t[3], t[2])`.

## 4. Độ phức tạp

Với `n` chuyến, `sorted` có thời gian O(n log n) trong trường hợp tổng quát và tạo list kết quả mới nên cần O(n) bộ nhớ phụ. List đầu vào không bị sửa.

## 5. Kiểm tra dữ liệu biên

Các kết quả dưới đây lấy từ việc chạy trực tiếp hai hàm sau khi sửa:

| Trường hợp | Đầu vào | Kết quả `by_price` | Kết quả `by_rating` |
|---|---|---|---|
| List rỗng | `[]` | `[]` | `[]` |
| Một chuyến | `[('A', '08:00', 100, 4.0)]` | `[('A', '08:00', 100, 4.0)]` | `[('A', '08:00', 100, 4.0)]` |
| Ba chuyến cùng giá, khác giờ | `[('A','09:00',100,4.0), ('B','05:00',100,4.0), ('C','07:00',100,4.0)]` | `[('B','05:00',100,4.0), ('C','07:00',100,4.0), ('A','09:00',100,4.0)]` | `[('A','09:00',100,4.0), ('B','05:00',100,4.0), ('C','07:00',100,4.0)]` |
| Ba chuyến cùng điểm, khác giá | `[('A','08:00',300,4.5), ('B','09:00',100,4.5), ('C','07:00',200,4.5)]` | `[('B','09:00',100,4.5), ('C','07:00',200,4.5), ('A','08:00',300,4.5)]` | `[('B','09:00',100,4.5), ('C','07:00',200,4.5), ('A','08:00',300,4.5)]` |

Các trường hợp trên đều cho kết quả như mong đợi: list rỗng và list một phần tử được giữ nguyên; cùng giá thì giờ tăng; cùng điểm thì giá tăng.
