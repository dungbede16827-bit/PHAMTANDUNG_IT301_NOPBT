# PHÂN TÍCH MÃ AI – BÀI 15

## 1. Các lỗi phát hiện

1. **Sai điều kiện đếm:** `buyers.count(b) > min_orders` phải là `>=` vì yêu cầu khách có số đơn lớn hơn hoặc bằng mức tối thiểu.
2. **Chưa chuẩn hóa mã:** Chưa dùng `strip().upper()`, nên `kh01`, `KH01 ` có thể bị xem là hai khách khác nhau.
3. **Chưa sắp xếp:** Kết quả được thêm theo thứ tự xuất hiện trong danh sách, chưa đảm bảo tăng dần.

## 2. Độ phức tạp của mã AI

- `buyers.count(b)`: O(n) cho mỗi lần gọi. Vòng lặp gọi nhiều lần nên tổng thời gian có thể là O(n²).
- `b not in result`: có thể mất O(n) mỗi lần kiểm tra; trong trường hợp nhiều khách đủ điều kiện, tổng thời gian cũng có thể là O(n²).
- Bộ nhớ phụ: O(n), vì danh sách `result` có thể chứa tối đa n khách hàng.

**Kết luận:** Mã AI có độ phức tạp thời gian O(n²), bộ nhớ O(n).

## 3. Hướng cải tiến

- Chuẩn hóa mã khách hàng trước khi xử lý.
- Với cách dùng `count()`, sửa điều kiện thành `>=` và sắp xếp kết quả.
- Cách nhanh hơn: tạo danh sách đã chuẩn hóa, sắp xếp danh sách rồi duyệt các mã liên tiếp để đếm số lần xuất hiện.
- Không sử dụng `set`, `dict` hoặc `collections`.

## 4. So sánh hai cách

| Tiêu chí | Cách dùng `count()` | Cách sắp xếp rồi đếm |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Tốc độ với 50.000 đơn | Chậm hơn | Nhanh hơn |
| Dễ đọc | Dễ hiểu | Cần hiểu cách sắp xếp và đếm |
| Phù hợp | Dữ liệu nhỏ | Dữ liệu lớn |

## 5. Nhật ký phản biện

- **Keep:** Giữ cách duyệt danh sách và mục tiêu đếm số đơn.
- **Modify:** Sửa điều kiện so sánh, chuẩn hóa mã và sắp xếp kết quả.
- **Remove:** Loại bỏ nhận xét sai về độ phức tạp O(n) và bộ nhớ O(1).

## 6. Kết luận

Mã AI ban đầu chưa đáp ứng đủ yêu cầu và có độ phức tạp O(n²). Cần sửa các lỗi về điều kiện đếm, chuẩn hóa và sắp xếp. Với dữ liệu lớn, cách sắp xếp rồi đếm phù hợp hơn.

**Lưu ý:** Bổ sung thời gian chạy thực tế của hai cách trên máy tính vào phần so sánh sau khi tự đo bằng bộ dữ liệu 50.000 đơn hàng.
