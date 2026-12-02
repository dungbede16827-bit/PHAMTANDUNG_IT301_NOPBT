# PHAN_TICH.md

## 1. Input / Output
- Xem bảng: chọn xem theo thứ tự gốc hoặc xếp hạng giảm dần; in danh sách tương ứng.
- Cộng doanh số: nhập mã nhân viên và doanh số đơn mới. Doanh số phải là số nguyên dương. Mã không tồn tại thì báo lỗi, bảng không đổi.
- Xóa nhân viên: nhập mã; xóa đúng nhân viên hoặc báo `Lỗi: Không có nhân viên <MÃ>`.
- Cao nhất/thấp nhất: không cần input; in hai nhân viên có doanh số lớn nhất và nhỏ nhất.
- Đếm KPI: nhập ngưỡng nguyên dương; đếm nhân viên có doanh số lớn hơn hoặc bằng ngưỡng.
- Trung bình: tính tổng doanh số chia số nhân viên, in một chữ số thập phân và dùng dấu phẩy.
- Thoát: in `Đã chốt bảng doanh số. Tạm biệt!`.

## 2. Xử lý trường hợp đặc biệt
- Danh sách rỗng: chức năng xem, cao/thấp và thống kê in `Chưa có nhân viên nào.`.
- Menu phụ sai: `Lựa chọn không hợp lệ.`
- Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
- Doanh số hoặc KPI không phải số nguyên dương: báo lỗi, không thay đổi dữ liệu.
- Doanh số bằng nhau: xếp hạng giữ thứ tự ban đầu; cao nhất/thấp nhất lấy người xuất hiện trước.

## 3. Luồng chương trình
1. Tạo dữ liệu bằng `make_staff()`.
2. Hiển thị menu chính trong vòng lặp.
3. Xem bảng: dùng bảng gốc hoặc tạo bản xếp hạng riêng.
4. Cập nhật: kiểm tra dữ liệu rồi cộng doanh số hoặc xóa nhân viên.
5. Cao nhất/thấp nhất: gọi `best_and_worst()`.
6. Thống kê: đếm KPI hoặc tính trung bình.
7. Chọn thoát thì in lời chào và kết thúc.

## 4. Xếp hạng: sort() và sorted()
- `sort()` sắp xếp trực tiếp danh sách gốc, làm thay đổi thứ tự bảng.
- `sorted()` tạo danh sách mới, giữ nguyên bảng gốc.
- Chọn `sorted()` vì thứ tự bảng gốc phải được bảo toàn.
- Sắp xếp ổn định nên nhân viên có doanh số bằng nhau vẫn giữ thứ tự ban đầu.
- Thời gian: O(n log n); bộ nhớ phụ: O(n) cho danh sách mới.

## 5. Tìm cao nhất và thấp nhất trong một lượt
- Nếu danh sách rỗng, trả về `(None, None)`.
- Lấy nhân viên đầu tiên làm cao nhất và thấp nhất ban đầu.
- Duyệt từng nhân viên còn lại đúng một lần.
- Chỉ cập nhật khi doanh số lớn hơn cao nhất hoặc nhỏ hơn thấp nhất.
- Dùng `>` và `<` để khi bằng nhau giữ nhân viên đứng trước.
- Thời gian: O(n); bộ nhớ phụ: O(1), vì chỉ dùng hai biến lưu kết quả.
- Nếu sắp xếp rồi lấy đầu/cuối thì mất O(n log n) thời gian và cần danh sách sắp xếp phụ. Một lượt duyệt O(n) phù hợp hơn vì chỉ cần tìm hai giá trị cực trị.

## 6. Các hàm nghiệp vụ
- `make_staff`: tạo bản sao dữ liệu mẫu.
- `add_sales`: cộng doanh số theo mã.
- `remove_staff`: xóa nhân viên theo mã.
- `best_and_worst`: tìm cao nhất và thấp nhất trong một vòng lặp.
- `count_kpi`: đếm nhân viên đạt KPI.
- `average_sales`: tính doanh số trung bình.
- Hàm nghiệp vụ không gọi `input()` hoặc `print()`; phần menu xử lý giao tiếp với người dùng.
