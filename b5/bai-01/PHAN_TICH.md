# Phân tích và thiết kế: Highlands Membership CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp đặc biệt / lỗi |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không có; dùng lịch sử hiện tại | Mỗi hóa đơn in một dòng theo thứ tự cũ đến mới, sau đó in tổng điểm và hạng | Lịch sử rỗng: `Chưa có hóa đơn nào.`; hóa đơn dưới 10.000đ cho 0 điểm |
| 2. Thêm hóa đơn | Chuỗi số tiền đồng | Thêm vào cuối danh sách; in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Không phải số nguyên hoặc ngoài 1.000–5.000.000: in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử giữ nguyên |
| 3. Đếm hóa đơn lớn | Ngưỡng là số nguyên dương | Đếm các hóa đơn có tiền lớn hơn hoặc bằng ngưỡng; in `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Không phải số nguyên dương: in `Lỗi: Ngưỡng phải là số nguyên dương`, rồi hỏi lại |
| 4. Hóa đơn lớn nhất | Không có; dùng lịch sử hiện tại | In `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.`; kết quả nghiệp vụ `largest([])` là `None` |
| 5. Thoát | Lựa chọn `5` | In `Cảm ơn quý khách. Hẹn gặp lại!` rồi kết thúc | — |
| Menu | Lựa chọn từ bàn phím | Chạy chức năng tương ứng | Giá trị khác `1`–`5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện menu lại |

Định dạng tiền dùng dấu chấm phân cách hàng nghìn và hậu tố `đ`. Hóa đơn 10.000đ cho 1 điểm vì phép chia lấy phần nguyên `10000 // 10000`.

## 2. Luồng chương trình

1. Tạo lịch sử ban đầu bằng `make_bills()`.
2. Hiện menu và nhận lựa chọn.
3. Với lựa chọn 1, in các hóa đơn theo thứ tự rồi tổng điểm và hạng; danh sách rỗng thì báo chưa có hóa đơn.
4. Với lựa chọn 2, nhận chuỗi tiền, xác thực và thêm hóa đơn. Khi thành công tính lại điểm mới; khi lỗi in thông báo và tiếp tục menu.
5. Với lựa chọn 3, lặp yêu cầu ngưỡng đến khi nhận được số nguyên dương, sau đó đếm đệ quy và in kết quả.
6. Với lựa chọn 4, lấy hóa đơn lớn nhất đệ quy và in kết quả hoặc thông báo danh sách rỗng.
7. Với lựa chọn 5, in lời chào tạm biệt và kết thúc. Lựa chọn menu khác hợp lệ sẽ báo lỗi và quay lại bước 2.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `total_points(bills)` | Danh sách rỗng trả `0` | Cộng `bills[0] // 10000` với `total_points(bills[1:])` | Mỗi lần bỏ phần tử đầu nên danh sách ngắn đi một; danh sách hữu hạn cuối cùng rỗng |
| `count_big(bills, threshold)` | Danh sách rỗng trả `0` | Cộng 1 nếu phần tử đầu đạt ngưỡng (nếu không thì 0) với kết quả trên phần còn lại | Mỗi lời gọi xử lý danh sách ngắn hơn một phần tử nên sẽ tới danh sách rỗng |
| `largest(bills)` | Danh sách rỗng trả `None`; một phần tử trả chính phần tử đó | Tìm lớn nhất ở phần còn lại, rồi so sánh với phần tử đầu | Mỗi lời gọi giảm độ dài một; cuối cùng đến danh sách một phần tử hoặc rỗng |

Các hàm chỉ đọc danh sách, không thay đổi lịch sử. Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
```

## 4. Hội viên có 5.000 hóa đơn

Với Python chạy mặc định, giới hạn độ sâu đệ quy thường khoảng 1.000 lời gọi. Vì mỗi hóa đơn tạo thêm một lời gọi, danh sách 5.000 hóa đơn sẽ vượt giới hạn và gây `RecursionError` trước khi tính xong. Các hàm vẫn đúng theo yêu cầu đệ quy cho danh sách nằm trong giới hạn; để xử lý 5.000 hóa đơn ổn định cần cách duyệt lặp hoặc tăng giới hạn đệ quy, nhưng tăng giới hạn có thể gây tràn ngăn xếp và không phải giải pháp an toàn chung.
