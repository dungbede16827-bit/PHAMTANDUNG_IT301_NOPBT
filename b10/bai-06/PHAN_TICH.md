# Phân tích lỗi: hàng chờ đóng gói cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần enqueue của mã ban đầu

Mã `enqueue` không cập nhật `tail` ở nhánh hàng đã có đơn. Sau TK101, `head` và `tail` cùng trỏ tới nút TK101. Enqueue TK102 gắn TK102 sau TK101 nhưng `tail` vẫn là TK101. Enqueue TK103 lại ghi `TK101.next = TK103`, làm mất liên kết tới TK102:

```text
head ─┐
      v
    [TK101] ──> [TK103] ──> None
      ^                    
      └── tail

[TK102] ──> None     (không còn reachable từ head)
```

Vì thế chỉ lấy được TK101 và TK103; `_size` vẫn tính TK102 nên sau đó báo rỗng dù size còn 1. `peek` cũ đọc `tail.value`, tình cờ trả TK101 trong trạng thái lỗi này.

## 2. Sửa enqueue; vì sao peek lộ lỗi; sửa peek

Sau khi `enqueue` nối nút mới sau tail, nó phải cập nhật `tail = node`. Chuỗi trở thành TK101 → TK102 → TK103, với head ở TK101 và tail ở TK103. Khi đó `peek()` đọc tail sẽ trả TK103, nhưng đơn tiếp theo nằm ở head; vì vậy `peek()` phải trả `head.value`.

## 3. Hàng rỗng rồi thêm 2 đơn sau khi sửa enqueue và peek

| Bước | head | tail | Chuỗi nút |
|---|---|---|---|
| Sau ba enqueue | TK101 | TK103 | TK101 → TK102 → TK103 → None |
| dequeue TK101 | TK102 | TK103 | TK102 → TK103 → None |
| dequeue TK102 | TK103 | TK103 | TK103 → None |
| dequeue TK103 (chưa sửa dequeue) | None | TK103 | TK103 → None, không còn reachable từ head |
| enqueue TK104 (chưa sửa dequeue) | None | TK104 | head không thấy nút; TK103 → TK104 → None |

Khi tail cũ còn khác None, enqueue TK104 nối nó vào nút TK103 bị tách khỏi head. Nếu enqueue TK105 tiếp, nó nối sau TK104; head vẫn None nên hai đơn mới không thể được lấy ra. Sau khi sửa dequeue, lấy nút cuối sẽ đặt cả head và tail về None; enqueue đầu tiên sau đó đặt cả hai cùng trỏ tới nút mới.

## 4. Sửa dequeue; vì sao enqueue dựa vào tail is None

Sau khi chuyển head sang nút kế tiếp, nếu head trở thành None thì queue vừa hết và dequeue phải đặt tail = None. `enqueue` dùng `tail is None` làm dấu hiệu hàng rỗng để biết nút mới phải vừa là head vừa là tail. Giữ tail cũ sẽ khiến lần enqueue sau nối vào chuỗi đã tách khỏi head.

## 5. Big-O; nếu không có tail

| Thao tác | Độ phức tạp |
|---|---|
| enqueue | O(1) |
| dequeue | O(1) |
| peek | O(1) |
| size | O(1) |

Nếu không lưu `tail`, `enqueue` phải đi từ head đến nút cuối để nối đơn mới, tốn O(n) thời gian.

## 6. Bộ dữ liệu thử

| Dữ liệu / thao tác | Kết quả mong đợi |
|---|---|
| Hàng 1 đơn: enqueue(A), peek(), dequeue(), size() | `A`, `A`, `0`; sau dequeue head và tail đều None |
| Lấy hết rồi thêm lại: enqueue(A), dequeue(), enqueue(X), dequeue() | `A`, rồi `X`; size cuối `0` |
| peek khi rỗng | `IndexError("hàng đợi rỗng")` |
| Thêm xen kẽ lấy: enqueue(A), enqueue(B), dequeue(), enqueue(C), dequeue(), dequeue() | `A`, `B`, `C` theo FIFO; size cuối `0` |

Test kiểm tra `q.tail is None` sau khi lấy hết vì kết quả dequeue riêng lẻ không thể phát hiện tail bị treo ở nút cũ. Một queue có thể trả đúng phần tử cuối nhưng vẫn ở trạng thái nội bộ hỏng; đơn mới enqueue sau đó sẽ không được nối vào head. Kiểm tra invariant head/tail bắt lỗi ngay tại bước queue rỗng.
