# Phân tích lỗi bỏ món khỏi giỏ hàng

## 1. Chạy tay `pop(0)` trên `["A", "B", "C"]` (mã cũ)

Ban đầu `_data = ["A", "B", "C"]`, `_size = 3`. Vòng dịch chạy với `j = 0, 1`:

| j | Phép gán | `_data` sau vòng | `_size` |
|---:|---|---|---:|
| 0 | `_data[0] = _data[1]` | `["B", "B", "C"]` | 3 |
| 1 | `_data[1] = _data[2]` | `["B", "C", "C"]` | 3 |

Hàm cũ trả về `"A"` nhưng thiếu giảm `_size` từ 3 xuống 2 và đặt ô cuối thành `None`. Vì thế `C` vẫn nằm trong vùng dữ liệu hợp lệ, còn phần tử cuối bị lặp.

## 2. Vì sao `pop()` trả đúng `"Chè"` mà giỏ vẫn còn `"Chè"`?

`pop()` mặc định chuẩn hóa chỉ số `-1` thành chỉ số cuối, lưu giá trị đó vào biến `value`, rồi trả `value`. Vòng dịch không chạy vì không có phần tử nào phía sau. Mã cũ không giảm `_size` và không xóa ô cuối, nên món được trả về vẫn thuộc phần giỏ đang được tính là hợp lệ.

## 3. Chạy tay `remove("Trà đá")` trên giỏ sau hai lần pop (mã cũ)

Trạng thái đầu là `["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]`, `_size = 5`. `pop` cũ dịch tham chiếu nhưng không thu nhỏ giỏ:

| `j` | So sánh | `_size` | `_data` sau vòng |
|---:|---|---:|---|
| 0 | `"Trà đá"` khớp; gọi `pop(0)` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` |
| 1 | `"Trà đá"` khác `"Bánh mì"` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` |
| 2 | `"Trà đá"` khác `"Chè"` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` |
| 3 | `"Trà đá"` khác `"Chè"` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` |
| 4 | `"Trà đá"` khác `"Chè"` | 5 | `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` |

Vòng lặp không dừng sau lần khớp vì không có `return` hoặc `break`. Với `pop` cũ, `_size` không đổi nên `range(self._size)` vẫn duyệt cả năm vị trí. Sau khi sửa `pop`, kích thước giảm nhưng `range` đã được tạo theo kích thước ban đầu; `remove` vẫn cần dừng ngay sau lần khớp đầu để đảm bảo đúng hợp đồng và không xét thêm phần tử.

## 4. Nếu `remove` không dừng sau lần khớp đầu

Với `pop` đã sửa, xóa ở chỉ số `j` sẽ đưa phần tử kế tiếp vào chính chỉ số `j`. Nếu vòng lặp tiếp tục tăng `j`, phần tử vừa dồn vào vị trí đó bị bỏ qua. Chẳng hạn `["Trà", "Trà"]`: xóa tại `j = 0` còn `["Trà"]`; vòng lặp tăng lên `j = 1` và kết thúc. Trường hợp này vẫn xóa đúng một bản sao nhưng chỉ do phần tử bị bỏ qua; khi có phần tử khác trước các bản sao, vòng lặp có thể bỏ bản sao kế tiếp một cách khó nhận ra. `return` ngay sau `pop(j)` thể hiện rõ yêu cầu chỉ xóa lần đầu.

## 5. `checks`, `moves` và độ phức tạp

Với giỏ có `n` món và không có phần tử trùng cần xét sau lần khớp đầu, `remove` so sánh đến khi gặp món hoặc hết giỏ. Khi tìm thấy ở chỉ số `j`, `checks = j + 1`, `moves = n - j - 1`; nếu không tìm thấy, `checks = n`, `moves = 0`. Vì vậy:

| Vị trí món cần bỏ | `checks` | `moves` |
|---|---:|---:|
| Đầu (`j = 0`) | 1 | `n - 1` |
| Cuối (`j = n - 1`) | `n` | 0 |
| Không có | `n` | 0 |

Tìm kiếm mất `O(n)` thời gian; dịch mảng khi xóa mất tối đa `O(n)`. Tổng thời gian `O(n)`, bộ nhớ phụ `O(1)`.

## 6. Bộ dữ liệu thử và kết quả mong đợi sau sửa

| Dữ liệu / thao tác | Kết quả mong đợi |
|---|---|
| Giỏ một món `["A"]`, gọi `pop()` | Trả `"A"`; giỏ `[]`, độ dài 0, ô đầu `_data[0]` là `None` |
| Giỏ rỗng `[]`, gọi `pop()` | Ném `IndexError("Chỉ số ngoài phạm vi phần tử")`; giỏ vẫn rỗng |
| `["Trà", "Trà"]`, gọi `remove("Trà")` | Chỉ xóa lần đầu; còn `["Trà"]`, độ dài 1 |
| `["Phở"]`, gọi `remove("Cơm")` | Ném `ValueError("không tìm thấy món")`; giỏ không đổi |

Với kịch bản trong `gio_mon.py`, đầu ra sau sửa là:

```text
Lấy món cuối: Chè | giỏ: ['Phở bò', 'Trà đá', 'Bánh mì', 'Trà đá']
Lấy món đầu: Phở bò | giỏ: ['Trà đá', 'Bánh mì', 'Trà đá']
Bỏ một Trà đá: ['Bánh mì', 'Trà đá'] | số món: 2
Bỏ Cơm tấm: không tìm thấy món
```
