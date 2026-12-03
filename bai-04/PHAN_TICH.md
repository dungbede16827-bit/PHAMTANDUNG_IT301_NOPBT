# Phân tích lỗi: số tháng tiết kiệm "Heo đất"

## 1. Chạy tay ví dụ 5 tháng

Với `balance = 1.000.000`, `goal = 5.000.000`, `monthly = 800.000`, chuỗi lời gọi là:

| Tầng | Số dư đầu tầng | Lời gọi tiếp theo | Kết quả của tầng |
|---:|---:|---:|---|
| 1 | 1.000.000 | 1.800.000 | Gặp `None` từ tầng 2 nên phép `None + 1` gây `TypeError` |
| 2 | 1.800.000 | 2.600.000 | Gặp `None` từ tầng 3 nên phép `None + 1` gây `TypeError` |
| 3 | 2.600.000 | 3.400.000 | Gặp `None` từ tầng 4 nên phép `None + 1` gây `TypeError` |
| 4 | 3.400.000 | 4.200.000 | Gặp `None` từ tầng 5 nên phép `None + 1` gây `TypeError` |
| 5 | 4.200.000 | 5.000.000 | Tầng 6 trả về `0`, nhưng biểu thức `0 + 1` không được `return`; tầng 5 trả về ngầm định `None` |
| 6 | 5.000.000 | Không gọi tiếp | `0` |

Cơ sở `balance == goal` ở tầng 6 trả về `0`. Nhưng tầng 5 chỉ tính `months_to_goal(...) + 1` mà không `return` biểu thức đó, vì vậy Python mặc định trả `None`. Khi tầng 4 thực hiện `None + 1`, Python phát sinh `TypeError`; các tầng trên cũng không thể tính tiếp. Cần `return months_to_goal(...) + 1` nếu giữ đệ quy.

## 2. Điều kiện đạt mục tiêu

Với số dư 0đ, mục tiêu 1.000.000đ, góp 300.000đ, số dư lần lượt là 0, 300.000, 600.000, 900.000, 1.200.000. Điều kiện `balance == goal` không bao giờ đúng vì bước góp cuối vượt mục tiêu. Nếu chỉ sửa thành `balance >= goal`, cơ sở sẽ đúng ở 1.200.000đ. Trong cách vòng lặp, kiểm tra `while balance < goal` dừng đúng khi số dư đạt hoặc vượt mục tiêu.

## 3. Góp 0đ hoặc số âm

Khi `monthly <= 0` và số dư còn dưới mục tiêu, số dư không tăng về phía cơ sở. Đệ quy tiếp tục mãi cho tới `RecursionError`. Phải kiểm tra `monthly <= 0` và trả `None` trước khi bắt đầu đệ quy/vòng lặp; cách cài đặt hiện tại đặt kiểm tra sau trường hợp số dư đã đạt, nên mục tiêu đã đạt vẫn trả 0 tháng dù mức góp không hợp lệ.

## 4. Vì sao đệ quy vẫn lỗi với 100 triệu

Từ 0đ, mỗi tháng góp 50.000đ, cần `100.000.000 / 50.000 = 2.000` lần góp (và xấp xỉ 2.001 khung lời gọi nếu tính cả lời gọi cơ sở). Đệ quy cần giữ các khung chưa hoàn tất trên call stack. Mức này vượt giới hạn mặc định khoảng 1.000 tầng của Python nên gây `RecursionError`, kể cả khi điều kiện dừng và `return` đã đúng.

## 5. Vòng lặp và bộ nhớ phụ

Vòng lặp cập nhật số dư và bộ đếm tháng đến khi đạt mục tiêu. Nó có thời gian O(n), nhưng chỉ giữ vài biến nên bộ nhớ phụ O(1). Đệ quy có n tầng lời gọi đang chờ trả về nên bộ nhớ phụ O(n), đồng thời bị giới hạn độ sâu của Python.

## 6. Vì sao không tăng recursion limit lên 100000

Tăng giới hạn không loại bỏ độ sâu O(n); nó chỉ cho phép call stack lớn hơn, có thể tiêu thụ nhiều bộ nhớ và làm tiến trình gặp lỗi nghiêm trọng hoặc bị sập. Mức giới hạn cao cũng không phù hợp cho mọi môi trường. Vòng lặp xử lý hàng chục nghìn tháng với bộ nhớ O(1), nên giải quyết đúng nguyên nhân.

## 7. Bộ dữ liệu thử và kết quả mong đợi

| Trường hợp | Lời gọi | Kết quả |
|---|---|---:|
| Số dư vượt mục tiêu | `months_to_goal(6_000_000, 5_000_000, 800_000)` | `0` |
| Góp vượt mục tiêu ở tháng cuối | `months_to_goal(0, 1_000_000, 300_000)` | `4` |
| Góp 0đ | `months_to_goal(1_000_000, 5_000_000, 0)` | `None` |
| Cần 20.000 tháng | `months_to_goal(0, 20_000, 1)` | `20_000` |
