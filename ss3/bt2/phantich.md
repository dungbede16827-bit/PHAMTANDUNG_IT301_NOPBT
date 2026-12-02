
# PHÂN TÍCH BÀI TOÁN FAHASA STOCK CLI

## 1. Mục tiêu
Xây dựng chương trình quản lý kho sách Fahasa bằng Python.

Mỗi đầu sách gồm:
- Mã sách
- Tên sách
- Số lượng tồn
- Giá bán

## 2. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| Xem kho | Danh sách sách | Danh sách và tổng giá trị kho |
| Nhập sách | Mã, tên, giá, số lượng | Thêm mới hoặc cộng dồn |
| Bán sách | Mã sách, số lượng bán | Số lượng tồn còn lại |
| Top 3 | Danh sách kho | 3 sách tồn nhiều nhất |
| Thoát | Lựa chọn 5 | Thông báo đóng sổ |

## 3. Luồng hoạt động

1. Khởi tạo danh sách sách mẫu.
2. Hiển thị menu.
3. Nhập lựa chọn.
4. Kiểm tra lựa chọn hợp lệ.
5. Thực hiện chức năng tương ứng.
6. Nếu có lỗi thì thông báo và quay lại menu.
7. Chọn 5 thì kết thúc chương trình.

## 4. Phân tích chức năng

### Chức năng 1: Xem kho
- Duyệt danh sách bằng for.
- Hiển thị thông tin từng sách.
- Tính tổng số đầu sách.
- Tính tổng số cuốn.
- Tính tổng giá trị tồn kho.

Công thức:
Giá trị tồn kho = Số lượng tồn × Giá bán.

### Chức năng 2: Nhập sách
- Nhập mã sách.
- Kiểm tra mã đã tồn tại chưa.
- Nếu đã tồn tại: nhập số lượng và cộng dồn.
- Nếu chưa tồn tại: nhập tên, giá và số lượng.
- Kiểm tra dữ liệu hợp lệ trước khi thay đổi kho.
- Nếu dữ liệu sai thì báo lỗi, không thay đổi kho.

### Chức năng 3: Bán sách
- Nhập mã và số lượng bán.
- Tìm sách trong kho.
- Kiểm tra mã có tồn tại.
- Kiểm tra số lượng bán hợp lệ.
- Kiểm tra số lượng bán không vượt số tồn.
- Nếu hợp lệ thì trừ số tồn.
- Nếu bán bằng số tồn thì số lượng còn lại bằng 0.

### Chức năng 4: Top 3
- Tạo danh sách phụ bằng sorted().
- Sắp xếp số lượng tồn giảm dần.
- Lấy 3 sách đầu tiên.
- Không thay đổi danh sách kho ban đầu.
- Nếu số lượng bằng nhau thì giữ thứ tự ban đầu.

Lý do không dùng sort():
sort() sắp xếp trực tiếp danh sách gốc, làm thay đổi thứ tự kho.

sorted() tạo danh sách mới nên không ảnh hưởng dữ liệu ban đầu.

Bộ nhớ phụ: O(n).

### Chức năng 5: Thoát
- In thông báo kết thúc.
- Dùng break để dừng vòng lặp.

## 5. Các trường hợp lỗi

- Số lượng nhập bằng 0.
- Số lượng nhập âm.
- Số lượng nhập là số thập phân.
- Số lượng nhập không phải số.
- Giá bán không phải số nguyên dương.
- Mã sách bị trống.
- Mã sách bị trùng khi thêm mới.
- Tên sách bị trống.
- Mã sách không tồn tại khi bán.
- Số lượng bán vượt tồn kho.
- Lựa chọn menu không hợp lệ.

Khi xảy ra lỗi, chương trình thông báo và không làm thay đổi dữ liệu kho.

## 6. Độ phức tạp Big-O

Gọi n là số đầu sách.

| Chức năng | Độ phức tạp |
|---|---|
| Xem kho | O(n) |
| Nhập sách | O(n) |
| Bán sách | O(n) |
| Top 3 | O(n log n) |
| Thoát | O(1) |
