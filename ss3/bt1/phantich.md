
# PHÂN TÍCH BÀI TOÁN GHTK DAILY ORDERS CLI

## 1. Mục tiêu
Xây dựng chương trình quản lý đơn hàng GHTK bằng Python trên màn hình dòng lệnh.

Mỗi đơn hàng gồm:
- Mã đơn
- Người nhận
- Quận
- Tiền thu hộ

## 2. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| Xem danh sách | Danh sách đơn | Danh sách và tổng tiền |
| Thêm đơn | Mã, tên, quận, tiền | Thông báo thành công hoặc lỗi |
| Tìm kiếm | Mã đơn | Thông tin đơn và số lần so sánh |
| Đếm theo quận | Tên quận | Số đơn trong quận |
| Thoát | Số 5 | Thông báo kết thúc |

## 3. Luồng hoạt động

1. Khởi tạo danh sách đơn hàng mẫu.
2. Hiển thị menu chức năng.
3. Người dùng nhập lựa chọn.
4. Kiểm tra lựa chọn hợp lệ.
5. Thực hiện chức năng tương ứng.
6. Nếu gặp lỗi, thông báo và tiếp tục chương trình.
7. Nếu chọn 5, kết thúc chương trình.

## 4. Phân tích từng chức năng

### Chức năng 1: Xem danh sách
- Duyệt toàn bộ danh sách bằng vòng lặp for.
- Hiển thị từng đơn hàng.
- Cộng tiền thu hộ của các đơn.
- In tổng số đơn và tổng tiền.

### Chức năng 2: Thêm đơn
- Nhập thông tin đơn hàng.
- Chuẩn hóa mã thành chữ in hoa.
- Kiểm tra mã trống và mã trùng.
- Kiểm tra tên người nhận và quận.
- Kiểm tra tiền thu hộ là số nguyên không âm.
- Dữ liệu hợp lệ thì thêm bằng append().
- Dữ liệu sai thì báo lỗi, không thay đổi danh sách.

### Chức năng 3: Tìm kiếm
- Chuẩn hóa mã cần tìm.
- Duyệt danh sách từ đầu.
- Mỗi lần kiểm tra tăng biến đếm 1.
- Nếu tìm thấy thì trả về đơn và dừng.
- Nếu không tìm thấy thì trả về None và tổng số lần so sánh.

Bảng số lần so sánh với 5 đơn mẫu:

| Vị trí mã cần tìm | Số lần |
|---|---:|
| Đầu danh sách | 1 |
| Vị trí thứ 3 | 3 |
| Cuối danh sách | 5 |
| Không tồn tại | 5 |

Với n đơn:
- Tốt nhất: 1 lần so sánh – O(1).
- Xấu nhất: n lần so sánh – O(n).

### Chức năng 4: Đếm theo quận
- Nhập tên quận.
- Chuyển về chữ thường.
- Duyệt danh sách.
- Nếu quận trùng nhau thì tăng biến đếm.
- Trả về tổng số đơn.

### Chức năng 5: Thoát
- In thông báo kết thúc.
- Sử dụng break để dừng vòng lặp.

## 5. Các trường hợp lỗi

- Mã đơn bị bỏ trống.
- Mã đơn đã tồn tại.
- Người nhận bị bỏ trống.
- Quận bị bỏ trống.
- Tiền thu hộ âm.
- Tiền thu hộ là số thập phân.
- Tiền thu hộ không phải số.
- Mã tìm kiếm viết thường hoặc có khoảng trắng.
- Mã tìm kiếm không tồn tại.
- Lựa chọn menu không hợp lệ.

Các lỗi khi thêm đơn được xử lý bằng ValueError và try/except.

Lựa chọn menu sai sẽ thông báo và yêu cầu nhập lại.

## 6. Độ phức tạp Big-O

Gọi n là số đơn hàng.

| Chức năng | Độ phức tạp |
|---|---|
| Xem danh sách | O(n) |
| Thêm đơn | O(n) |
| Tìm kiếm | O(n) |
| Đếm theo quận | O(n) |
| Thoát | O(1) |

