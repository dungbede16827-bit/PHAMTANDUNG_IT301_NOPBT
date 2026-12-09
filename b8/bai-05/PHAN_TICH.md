# Phân tích lỗi: thống kê thời lượng danh sách phát

## 1. 8:48 là bao nhiêu giây? Thiếu số giây của bài nào? Vòng lặp bắt đầu từ node nào?

`8:48` = 8 × 60 + 48 = **528 giây**. So với tổng đúng 743 giây, còn thiếu 743 − 528 = **215 giây**, đúng bằng thời lượng bài `ZM001`. Vì vậy vòng lặp bắt đầu từ node thứ hai (`playlist.head.next`), bỏ qua node `head`.

## 2. Dòng khởi tạo current đã sửa; kết quả trên danh sách rỗng

Khởi tạo bằng `current = playlist.head` để duyệt từ bài đầu tiên. Với danh sách rỗng, `head` là `None`, vòng lặp không chạy và `total_seconds` trả về `0`; không có lỗi truy cập `.next`.

## 3. Kiểu dữ liệu đang được so sánh trong longest_song; vì sao "95" > "248" là True

Hai biểu thức `split(" - ")[1]` là chuỗi (`str`). Chuỗi được so sánh theo thứ tự từ điển, ký tự đầu tiên của `"95"` là `9` và của `"248"` là `2`; vì `9` đứng sau `2`, nên `"95" > "248"` là `True`, dù 95 nhỏ hơn 248 về số học.

## 4. Với "ZM001 - 95", "ZM002 - 1000" mã hiện tại chọn bài nào? Phép so sánh đúng

Mã so sánh chuỗi chọn `ZM001 - 95`, vì chuỗi `"1000"` không lớn hơn `"95"` theo thứ tự từ điển. Cần đổi cả hai thời lượng sang số nguyên: `int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1])`. Khi đó chọn đúng `ZM002 - 1000`.

## 5. Hai bài cùng số giây: giữ bài nào, vì sao

Giữ bài đứng trước. Điều kiện cập nhật dùng `>` chứ không dùng `>=`; khi thời lượng bằng nhau, `best` không bị thay thế.

## 6. Kiểm tra cần thêm để danh sách rỗng trả về None

Trước khi đặt `best` hoặc truy cập `head.next`, kiểm tra `if playlist.head is None: return None`.

## 7. Vì sao format_duration(185) ra 3:5; cách sửa

`str(rest)` đổi 5 thành `"5"` mà không thêm số 0. Định dạng phần giây với chiều rộng hai chữ số, chẳng hạn `f"{minutes}:{rest:02d}"`, để kết quả là `3:05`.

## 8. Các hàm có làm đổi danh sách không? Big-O thời gian

Không. Hai hàm thống kê chỉ đọc các node và đi theo liên kết `next`; `format_duration` chỉ tính toán và tạo chuỗi. `total_seconds` và `longest_song` duyệt tối đa n node nên mỗi hàm có thời gian O(n); bộ nhớ phụ trợ là O(1), không tính chuỗi kết quả định dạng.
