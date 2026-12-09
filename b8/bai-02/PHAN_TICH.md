# Phân tích lỗi: danh sách phát Zing MP3

## 1. Danh sách sau từng lệnh add_last (mã hiện tại)

| Sau lệnh | Các node từ head | tail đang trỏ tới |
|---|---|---|
| `add_last("ZM001")` | `ZM001 -> None` | `ZM001` |
| `add_last("ZM002")` | `ZM001 -> ZM002 -> None` | `ZM001` |
| `add_last("ZM003")` | `ZM001 -> ZM003 -> None` | `ZM001` |

Sau lệnh thứ hai, `tail` vẫn trỏ tới node `ZM001` vì nhánh danh sách không rỗng chưa cập nhật `tail`.

## 2. Vì sao ZM002 biến mất?

Khi thêm `ZM002`, mã cũ gán `self.tail.next = node`, tức `ZM001.next = ZM002`, nhưng không dời `tail` khỏi `ZM001`. Lần thêm `ZM003` tiếp tục gán `ZM001.next = ZM003`, ghi đè liên kết tới `ZM002`. Node `ZM002` không còn được node nào trong danh sách reachable từ `head` trỏ tới.

## 3. Dòng lệnh cần thêm trong add_last, và thêm ở nhánh nào

Trong nhánh `else` (danh sách không rỗng), sau `self.tail.next = node`, thêm `self.tail = node`. Như vậy `tail` luôn trỏ tới node vừa được nối ở cuối.

## 4. head và tail của morning sau add_first("ZM010")

`head` trỏ tới node `ZM010`, nhưng `tail` vẫn là `None`: `add_first` cũ chỉ cập nhật `head`.

## 5. Vì sao self.tail.next = node báo AttributeError?

`add_last` thấy `head` khác `None` nên vào nhánh `else`, nhưng `tail` vẫn là `None`. Vì vậy truy cập `self.tail.next` tương đương `None.next`, gây `AttributeError`.

## 6. add_first cần làm thêm gì khi danh sách đang rỗng?

Sau khi gán `head = node`, nếu `tail` đang là `None` thì cũng gán `tail = node`. Node đầu tiên đồng thời là node cuối.

## 7. Vì sao số bài là 3? Phương thức nào quên tăng size?

Ba lần gọi `add_last` mỗi lần tăng `size` một đơn vị; `add_first` không tăng `size`, nên thêm `ZM000` mà tổng vẫn là 3. Phương thức quên tăng `size` là `add_first`; cần tăng đúng một lần trong mỗi lần thêm.

## 8. Sau khi sửa, hai thao tác còn là O(1) không? Vì sao?

Có. `add_first` chỉ tạo node và cập nhật một số tham chiếu, `size`; `add_last` dùng trực tiếp `tail` để nối node rồi cập nhật `tail` và `size`. Không phương thức nào phải duyệt qua danh sách, nên mỗi thao tác chạy trong O(1).
