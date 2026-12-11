# Phân tích lỗi: hoàn tác, làm lại trong trình soạn mô tả

## 1. Chạy tay kịch bản với mã ban đầu

Ký hiệu `A`, `B`, `C` lần lượt là “Tai nghe”, “không dây”, “chống ồn”. Trạng thái sau từng thao tác:

| Thao tác | parts | undo_stack | redo_stack |
|---|---|---|---|
| Ban đầu | `[]` | `[]` | `[]` |
| write(A) | `[A]` | `[A]` | `[]` |
| write(B) | `[A, B]` | `[A, B]` | `[]` |
| write(C) | `[A, B, C]` | `[A, B, C]` | `[]` |
| undo() | `[A, B]` | `[A, B]` | `[C]` |
| redo() (mã cũ chỉ thêm vào parts) | `[A, B, C]` | `[A, B]` | `[]` |
| undo() (lấy B khỏi undo_stack, nhưng lấy C khỏi parts) | `[A, B]` | `[A]` | `[B]` |
| write(pin 30 giờ) | `[A, B, pin]` | `[A, pin]` | `[B]` |
| redo() (mã cũ chỉ thêm vào parts) | `[A, B, pin, B]` | `[A, pin]` | `[]` |
| undo() (lấy pin khỏi undo_stack, nhưng lấy B khỏi parts) | `[A, B, pin]` | `[A]` | `[pin]` |
| undo() | `[A, B]` | `[]` | `[pin, A]` |
| undo() kế tiếp | **lỗi trước khi đổi trạng thái** | `[]` | `[pin, A]` |

`undo_stack` chỉ còn `A` sau chuỗi cũ: thao tác `redo()` không đẩy phần viết lại về `undo_stack`, nên các ngăn xếp mất đồng bộ với `parts`. Lần undo thứ hai sau đó pop rỗng và gây `IndexError`, dù `parts` vẫn còn hai cụm. Thao tác redo cũ cũng để cụm `B` hiện lại sau nội dung mới.

## 2. Sửa redo; kiểm tra lại

`redo()` phải pop cụm khỏi `redo_stack`, nối vào `parts`, rồi push cụm đó về `undo_stack`. Với chuỗi write(A), write(B), undo(), redo(), undo(), trạng thái lần lượt là:

| Thao tác | parts | undo_stack | redo_stack |
|---|---|---|---|
| write(A), write(B) | `[A, B]` | `[A, B]` | `[]` |
| undo() | `[A]` | `[A]` | `[B]` |
| redo() | `[A, B]` | `[A, B]` | `[]` |
| undo() | `[A]` | `[A]` | `[B]` |

Vì vậy “làm lại rồi hoàn tác” gỡ đúng cụm vừa được làm lại.

## 3. Viết mới rồi làm lại; sửa write

Sau khi sửa `redo`, với write(A), write(B), undo(), write(X), write làm mới hai ngăn xếp: parts `[A, X]`, undo_stack `[A, X]`, redo_stack `[]`. Lệnh redo tiếp theo không làm gì; kết quả đúng là `A X`. Nếu không xóa `redo_stack`, lệnh đó sẽ khôi phục B và tạo nội dung sai `A X B`.

## 4. Undo khi không còn gì và xử lý lỗi

`undo()` kiểm tra `undo_stack` trước khi pop; nếu rỗng thì trả về ngay, giữ nguyên trạng thái. Không nên bao `try/except` quanh toàn bộ hàm vì nó có thể che các lỗi không liên quan (chẳng hạn lỗi đồng bộ giữa `parts` và stack), khiến hỏng trạng thái khó phát hiện. Kiểm tra điều kiện cụ thể trước thao tác pop là rõ ràng hơn.

## 5. Big-O

Với n là số cụm hiện có, `write`, `undo`, `redo` đều O(1) thời gian (append/pop cuối list amortized O(1)); `text()` O(n) thời gian và O(n) bộ nhớ cho chuỗi kết quả.

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi |
|---|---|
| undo() khi chưa viết | `''` |
| redo() khi chưa undo | `''` |
| write(A), write(B); undo() × 2; redo() × 2 | `A B` |
| write(A), write(B); undo(); write(X); redo() | `A X` |

Hai ngăn xếp phù hợp vì hoàn tác xử lý thao tác gần nhất trước (LIFO), và làm lại cũng xử lý phần vừa hoàn tác gần nhất trước. Hàng đợi xử lý phần cũ nhất trước (FIFO), trái với thứ tự cần thiết.
