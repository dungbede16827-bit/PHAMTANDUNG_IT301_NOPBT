
# PHÂN TÍCH BÀI TOÁN VIETJET CHECK-IN CLI

## 1. Mục tiêu
Xây dựng chương trình quản lý hành khách check-in chuyến bay VJ123.

Mỗi hành khách gồm:
- Mã đặt chỗ
- Họ tên
- Hành lý ký gửi (kg)

Danh sách luôn được sắp xếp tăng dần theo mã đặt chỗ.

## 2. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| Xem danh sách | Cách xem, số k | Danh sách hành khách |
| Check-in | Mã, họ tên, hành lý | Vị trí chèn và tổng khách |
| Tra cứu | Cách tìm, mã đặt chỗ | Thông tin khách và số lần so sánh |
| Thống kê | Danh sách hành khách | Tổng kg và số khách vượt 20 kg |
| Thoát | Lựa chọn 5 | Thông báo đóng quầy |

## 3. Luồng hoạt động

1. Khởi tạo danh sách hành khách.
2. Hiển thị menu chính.
3. Nhập lựa chọn.
4. Kiểm tra lựa chọn hợp lệ.
5. Thực hiện chức năng tương ứng.
6. Nếu dữ liệu sai thì thông báo lỗi.
7. Quay lại menu chính.
8. Chọn 5 để kết thúc.

## 4. Phân tích chức năng

### Chức năng 1: Xem danh sách
- Chọn xem toàn bộ, k người đầu hoặc k người cuối.
- Nếu chọn k người thì kiểm tra k là số nguyên dương.
- Dùng slicing để lấy phần cần hiển thị.
- Nếu k lớn hơn số hành khách thì hiển thị toàn bộ.

### Chức năng 2: Check-in
- Nhập mã, họ tên và hành lý.
- Chuyển mã thành chữ in hoa.
- Kiểm tra mã đúng định dạng 2 chữ cái và 3 chữ số.
- Kiểm tra mã không bị trùng.
- Kiểm tra họ tên không trống.
- Kiểm tra hành lý từ 0 đến 40 kg.
- Tìm vị trí chèn phù hợp.
- Dùng insert() để chèn hành khách.
- Danh sách vẫn giữ thứ tự tăng dần.

### Chức năng 3: Tra cứu
Có hai phương pháp:

1. Tìm tuần tự:
- Duyệt từ đầu đến cuối.
- So sánh từng mã.
- Tìm thấy thì dừng.
- Không thấy thì duyệt hết danh sách.

2. Tìm có dừng sớm:
- Duyệt từ đầu.
- Nếu mã trùng thì trả về kết quả.
- Nếu mã hiện tại lớn hơn mã cần tìm thì dừng.
- Vì danh sách đã tăng dần nên không cần tìm tiếp.

Bảng số lần so sánh:

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---:|---:|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Nhận xét:
- AA000 tiết kiệm 5 lần so sánh.
- CA000 tiết kiệm 3 lần so sánh.
- DN452 không tiết kiệm.
- ZZ999 không tiết kiệm.

Độ phức tạp:
- Tìm tuần tự: O(n).
- Tìm có dừng sớm: O(n) trong trường hợp xấu nhất.

### Chức năng 4: Thống kê hành lý
- Tạo biến tổng kg bằng 0.
- Tạo biến đếm khách vượt 20 kg bằng 0.
- Duyệt trực tiếp danh sách.
- Cộng hành lý từng người.
- Nếu hành lý lớn hơn 20 kg thì tăng biến đếm.
- In kết quả.

Bộ nhớ phụ O(1) vì chỉ sử dụng hai biến đếm, không tạo danh sách phụ.

## 5. Các trường hợp lỗi

- Mã đặt chỗ sai định dạng.
- Mã đặt chỗ đã tồn tại.
- Họ tên trống.
- Hành lý không phải số nguyên.
- Hành lý nhỏ hơn 0 hoặc lớn hơn 40.
- Số hành khách cần xem không hợp lệ.
- Menu phụ không hợp lệ.
- Menu chính không hợp lệ.

Khi dữ liệu sai, chương trình thông báo lỗi và không làm thay đổi danh sách.

## 6. Độ phức tạp Big-O

Gọi n là số hành khách.

| Chức năng | Độ phức tạp |
|---|---|
| Xem danh sách | O(n) |
| Check-in | O(n) |
| Tìm tuần tự | O(n) |
| Tìm có dừng sớm | O(n) |
| Thống kê hành lý | O(n) |
| Thoát | O(1) |

Check-in gồm tìm vị trí O(n) và chèn phần tử O(n).

