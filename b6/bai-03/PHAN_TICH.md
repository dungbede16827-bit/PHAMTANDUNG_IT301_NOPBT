# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

Mã hiện tại dùng `pop()` nên lấy phần tử cuối. Nội dung hàng được ghi theo thứ tự từ đầu hàng đến cuối hàng.

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| Ban đầu | `[]` | — |
| `join("YC01")` | `[YC01]` | — |
| `join("YC02")` | `[YC01, YC02]` | — |
| `join("YC03")` | `[YC01, YC02, YC03]` | — |
| `join("YC04")` | `[YC01, YC02, YC03, YC04]` | — |
| `serve()` | `[YC01, YC02, YC03]` | `YC04` |
| `serve()` | `[YC01, YC02]` | `YC03` |
| `position("YC04")` | `[YC01, YC02]` | Phát sinh `ValueError`; kịch bản dừng |

Thao tác `serve()` sai vì `pop()` lấy người vào sau cùng. Nó phải lấy đầu hàng để người đặt trước được phục vụ trước.

## 2. Sửa `serve`; Big-O và quy mô hàng

Dùng `self._items.pop(0)` sau khi kiểm tra hàng rỗng; nếu rỗng trả `None`. `pop(0)` lấy đúng người đầu hàng nhưng list phải dồn các tham chiếu còn lại sang trái, nên thời gian là **O(n)**.

Với 300 người, mỗi lần phục vụ cần dịch chuyển tối đa 299 tham chiếu. Với 200.000 người, lần đầu có thể dịch chuyển 199.999 tham chiếu. Vì vậy cách này đáp ứng đúng thứ tự nhưng chi phí mỗi lần phục vụ tăng tuyến tính theo số người còn trong hàng.

## 3. `position`

`list.index(code)` trả chỉ số bắt đầu từ 0, trong khi số thứ tự cho khách bắt đầu từ 1. Cộng 1 vào chỉ số tìm được để trả vị trí đúng. Nếu mã không có trong list, `index` phát sinh `ValueError`; bản sửa duyệt list, trả `index + 1` khi thấy mã và trả `None` nếu duyệt hết.

## 4. `cancel`

`list.remove(code)` phát sinh `ValueError` khi mã không có trong hàng. Bản sửa tìm mã trước; nếu tìm thấy thì xóa tại chỉ số đó và trả `True`, nếu duyệt hết thì trả `False`. Xóa phần tử giữa list còn phải dịch chuyển các phần tử phía sau, tối đa O(n).

## 5. Số phần tử xét trong trường hợp xấu nhất

`position` xét tối đa **n phần tử** (khi mã ở cuối hoặc không có). `cancel` cũng xét tối đa **n phần tử** theo vòng lặp tìm mã; thao tác xóa có thể dịch chuyển tối đa n − 1 tham chiếu. Cả hai có thời gian O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu / thao tác | Kết quả mong đợi |
|---|---|
| Hàng rỗng: `serve()`, `size()` | `None`, `0` |
| Hàng `[YC01, YC02]`: `cancel("YC09")` | `False`; hàng vẫn `[YC01, YC02]` |
| Hàng `[YC01, YC02, YC03]`: `position("YC01")` | `1` |
| Hàng `[YC01, YC02, YC03]`: `position("YC03")` | `3` |

Kịch bản chính sau sửa in:

```text
Phục vụ: YC01 YC02
Vị trí của YC04: 2
Vị trí của YC09: None
Hủy YC03: True | hủy YC09: False
Phục vụ: YC04 | tiếp: None | còn lại: 0
```
