# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay `k = 3`

Đầu vào: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`.

| Lượt `i` | Giá nhỏ nhất tìm được | List sau lượt |
|---:|---:|---|
| 0 | 75 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 1 | 99 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 2 | 99 | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

Ba giá đầu là đúng `[75, 99, 99]`, nhưng thao tác đã sắp xếp một phần trực tiếp trên list mà trang shop đang dùng. Vì thế thứ tự đăng bán bị thay đổi.

## 2. Lỗi đổi list gốc

Dòng hoán đổi `prices[i], prices[min_index] = ...` sửa list đầu vào tại chỗ. Tạo bản sao `ket_qua = prices[:]`, rồi tìm và đổi chỗ trên bản sao; trả về phần đầu của bản sao. Cách này vẫn dùng Selection sort từng lượt và giữ nguyên list gốc.

## 3. Lỗi với `k` âm

Với `k = -2`, `range(-2)` chạy 0 lượt, nhưng `prices[:-2]` lấy tất cả phần tử trừ hai phần tử cuối. Trên list 9 giá, kết quả là 7 giá đầu của list sau (có thể đã bị đổi từ lần gọi trước). `k = 0` tình cờ trả `[]` vì `prices[:0]` là lát cắt rỗng. Bản sửa trả `[]` ngay khi `k <= 0`.

## 4. Lỗi khi `k` lớn hơn số món

Với 4 giá và `k = 10`, vòng lặp hoàn tất lượt `i = 0, 1, 2, 3`. Ở lượt `i = 4`, `min_index = 4`; vòng trong không chạy, rồi dòng hoán đổi truy cập `prices[4]` và gây `IndexError`. Giới hạn số lượt bằng `min(k, len(prices))` để chỉ chạy tối đa số phần tử.

## 5. Số phép so sánh của k lượt

Ở lượt `i`, vòng trong so sánh `n - i - 1` cặp. Tổng cho `k` lượt hợp lệ là:

`(n - 1) + (n - 2) + ... + (n - k) = k(2n - k - 1) / 2`.

Với `n = 2.000`, `k = 5`: `5 × (4.000 - 5 - 1) / 2 = 9.985` phép so sánh. Xếp toàn bộ bằng Selection sort tốn `2.000 × 1.999 / 2 = 1.999.000` phép so sánh.

## 6. Khi nào chạy k lượt

Chạy k lượt khi chỉ cần k giá đầu và k nhỏ hơn nhiều so với n; không cần xác định thứ tự của phần còn lại. Nếu cần hiển thị toàn bộ list đã xếp thì phải xếp hết. Hai cách Selection sort tốn bằng nhau khi `k = n` (và cũng bằng nhau về 0 phép so sánh ở trường hợp rỗng); khi `k` gần n, lợi ích giảm dần.

## 7. Bộ nhớ phụ

Bản sao `ket_qua` dùng `O(n)` bộ nhớ phụ theo số giá đầu vào. Có thể giữ list gốc mà không chép cả list bằng cách duy trì một cấu trúc heap kích thước tối đa k, hoặc dùng chỉ số/vị trí gián tiếp để lựa chọn phần tử; các cách đó cần thiết kế thêm để vẫn xuất kết quả tăng dần.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng, `cheapest_k([], 3)` | `[]` | `[]` |
| `[3, 1, 2]`, `k = 0` | `[]` | `[]` |
| `[3, 1, 2]`, `k = -2` | `[]` | `[]` |
| `[120, 80, 95, 60]`, `k = 10` | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| `[5, 2, 2, 4]`, `k = 3` | `[2, 2, 4]` | `[2, 2, 4]` |

Các kết quả thực tế ở cột cuối được xác nhận bằng `pytest -q`.
