# Phân tích và thiết kế: tổng đài Mobifone

## 1. Dữ liệu và Input/Output

Mỗi cuộc gọi được lưu thành tuple `(mã, số điện thoại)` trong một node. `head` trỏ tới cuộc gọi sẽ được nhận kế tiếp; `tail` trỏ tới cuộc gọi mới nhất. `_size` lưu số cuộc gọi đang chờ. `issued` là bộ đếm mã đã cấp, không giảm khi nhận cuộc gọi.

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem hàng chờ | Chọn `1` | In từng cuộc gọi từ đầu tới cuối, rồi `Đang chờ: <n> cuộc gọi`. Hàng rỗng in `Đang chờ: 0 cuộc gọi`. | Không làm thay đổi hàng đợi. |
| Có cuộc gọi đến | Chọn `2`, nhập số điện thoại | Số hợp lệ được chuẩn hóa bằng cách bỏ khoảng trắng hai đầu; cấp mã kế tiếp và nối cuối hàng. In `Đã xếp CGxxx (<số>), vị trí <n>.` | Sai độ dài, có ký tự không phải chữ số, hoặc không bắt đầu bằng `0`: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Số đã có trong hàng: `Lỗi: Số <số> đang trong hàng chờ`. Số đã nghe xong được phép gọi lại và nhận mã mới. Lỗi không cấp mã. |
| Nhận cuộc gọi | Chọn `3` | Lấy đầu hàng và in `Đang nghe CGxxx (<số>).` | Hàng rỗng: nghiệp vụ báo `Không có cuộc gọi đang chờ`; CLI in `Lỗi: Không có cuộc gọi đang chờ`. Nhận node cuối cùng phải đặt cả `head` và `tail` thành `None`. |
| Xem cuộc gọi tiếp theo | Chọn `4` | In `Tiếp theo: CGxxx (<số>)`. | Khi rỗng in `Không có cuộc gọi đang chờ.`. Dùng `peek`, không thay đổi hàng hoặc `_size`; xem nhiều lần vẫn cùng cuộc gọi. |
| Thoát | Chọn `5` | In `Tổng đài kết thúc ca trực. Tạm biệt!` rồi kết thúc vòng lặp. | — |
| Lựa chọn menu không hợp lệ | Chuỗi khác `1`–`5` | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục. | Không làm dừng chương trình. |

Các hàm nghiệp vụ không đọc hoặc in dữ liệu. `incoming` và `answer` báo lỗi bằng exception để CLI trình bày thông báo và tiếp tục nhận lựa chọn.

## 2. Luồng chương trình

```text
Tạo hàng chờ mẫu bằng make_queue
Lặp:
    In menu, đọc lựa chọn
    Nếu 1: duyệt waiting để in danh sách và size
    Nếu 2: đọc số; gọi incoming; in kết quả hoặc bắt ValueError và in Lỗi
    Nếu 3: gọi answer; in kết quả hoặc bắt ValueError và in Lỗi
    Nếu 4: nếu rỗng thì báo rỗng, nếu không thì peek và in
    Nếu 5: in lời chào, dừng
    Nếu khác: báo lựa chọn không hợp lệ, lặp tiếp
```

`incoming`: chuẩn hóa số → xác thực đủ 10 chữ số và bắt đầu bằng `0` → duyệt các node đang chờ để từ chối số trùng → tăng `issued` → tạo mã `CG` kèm số thứ tự 3 chữ số → enqueue tuple và trả về.

`answer`: nếu rỗng thì báo lỗi; nếu có phần tử thì dequeue đầu hàng và trả về tuple.

## 3. Trạng thái `head`, `tail` khi lấy hết rồi nhận cuộc gọi mới

Ký hiệu `A → B` biểu diễn liên kết `next`; `H` và `T` lần lượt đánh dấu node `head` và `tail`.

| Thao tác | Các node sau thao tác | head | tail |
|---|---|---|---|
| Bắt đầu | `H A → B → C T` | A | C |
| Nhận A | `H B → C T` | B | C |
| Nhận B | `H C T` | C | C |
| Nhận C (cuối cùng) | `(rỗng)` | `None` | `None` |
| Cuộc gọi mới D đến | `H D T` | D | D |

Khi enqueue vào hàng rỗng, cả hai đầu cùng trỏ node mới. Khi dequeue làm `head` thành `None`, phải xóa `tail` về `None` để lần enqueue sau nhận diện hàng rỗng đúng.

## 4. Thiết kế và độ phức tạp

Cần `head` để đọc/lấy cuộc gọi đầu trong O(1), và `tail` để nối cuộc gọi mới ở cuối trong O(1), không phải duyệt toàn bộ hàng. `_size` giúp trả số lượng trong O(1).

| Phương thức | Big-O thời gian | Ghi chú |
|---|---:|---|
| `enqueue` | O(1) | Nối node ở `tail`; cập nhật hai đầu nếu hàng rỗng. |
| `dequeue` | O(1) | Bỏ node ở `head`; cập nhật `tail` nếu vừa lấy node cuối. |
| `peek` | O(1) | Đọc `head`, không thay đổi cấu trúc. |
| `is_empty` | O(1) | Kiểm tra `_size`. |
| `size` | O(1) | Trả `_size`. |
| `incoming` | O(n) | Cần tìm số điện thoại trùng trong các cuộc gọi đang chờ; enqueue sau đó là O(1). |
| `waiting` | O(n) | Duyệt để tạo danh sách phục vụ hiển thị. |

`list.pop(0)` phải dịch chuyển các phần tử còn lại sang trái, nên tốn O(n) mỗi lần lấy ở đầu; hàng dài làm thời gian nhận cuộc gọi tăng theo số phần tử. LinkedQueue chỉ cập nhật `head` và liên kết trong O(1). Danh sách trong `waiting` chỉ là kết quả tạm để hiển thị, không dùng làm bộ lưu hàng chờ.
