# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

Mỗi mẫu là chuỗi ký tự. `LinkedStack` lưu các ngoặc mở chưa ghép dưới dạng `(ký_tự, vị_trí)`, với đỉnh ở `head`. Vị trí tính từ 1 trên chuỗi đã bỏ khoảng trắng hai đầu khi mẫu được nhập vào chức năng thêm/kiểm tra.

| Chức năng | Input | Output thường | Bẫy và xử lý |
|---|---|---|---|
| Xem mẫu in | Chọn `1` | In các mẫu theo thứ tự, đánh số từ 1. | Danh sách rỗng thì không có dòng mẫu để in. |
| Thêm mẫu | Chọn `2`, nhập chuỗi | `clean` bỏ khoảng trắng biên; nếu 1–200 ký tự và ngoặc hợp lệ thì thêm cuối danh sách, in `Đã thêm mẫu <n>.` | Trống hoặc trên 200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Sai ngoặc/nháy: `Lỗi: <chi tiết tại vị trí>`. Mẫu lỗi không được thêm. |
| Kiểm tra mẫu | Chọn `3`, chọn cách `1` hoặc `2`, nhập chuỗi | Cách 1 chỉ in `Hợp lệ` / `Không hợp lệ`; cách 2 in `Hợp lệ` hoặc thông báo lỗi chi tiết. | Menu phụ sai: `Lựa chọn không hợp lệ.`. Mẫu trống/quá dài: cùng thông báo giới hạn, chương trình tiếp tục. Ngoặc trong nháy kép được bỏ qua; nháy chưa đóng báo vị trí dấu nháy mở. |
| Thoát | Chọn `4` | In `Đã lưu các mẫu in. Tạm biệt!` và kết thúc. | — |
| Menu chính sai | Chuỗi không phải `1`–`4` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi lặp tiếp. | Không làm dừng chương trình. |

`check_template` trả `None` nếu hợp lệ hoặc chuỗi lỗi đầu tiên. Bốn dạng lỗi: dấu đóng không có dấu mở; dấu đóng không khớp (báo cả vị trí dấu mở trên đỉnh); nháy kép mở chưa đóng; còn ngoặc mở (báo ngoặc gần cuối nhất). Ngoặc bên trong cặp nháy kép bị xem là văn bản nguyên văn.

## 2. Luồng chương trình

```text
Khởi tạo danh sách bằng make_templates
Lặp:
    In menu, đọc lựa chọn
    1: in các mẫu hiện có
    2: đọc mẫu, clean, check_template
       hợp lệ thì thêm; lỗi thì in Lỗi và không thay đổi danh sách
    3: hỏi chế độ
       sai thì báo lỗi menu phụ
       đúng thì đọc mẫu, clean, gọi check_template
       chế độ 1 in đúng/sai; chế độ 2 in chi tiết
    4: in lời chào và dừng
    lựa chọn khác: báo sai và tiếp tục
```

Trong `check_template`, duyệt ký tự trái sang phải. Dấu `"` bật/tắt trạng thái trong chuỗi trích dẫn và ghi vị trí dấu mở. Khi đang trong trích dẫn, bỏ qua mọi ngoặc. Ngoài trích dẫn, dấu mở được push cùng vị trí; dấu đóng kiểm tra stack: rỗng thì không có dấu mở, khác cặp với đỉnh thì báo không khớp, đúng cặp thì pop. Kết thúc chuỗi, ưu tiên báo nháy chưa đóng; nếu không thì báo ngoặc mở trên đỉnh stack.

## 3. Chạy tay `check_template`

Ngăn xếp ghi theo thứ tự đáy → đỉnh; chỉ thay đổi tại ký tự ngoặc ngoài nháy kép.

### Mẫu `Giảm (10%]`

| Vị trí | Ký tự | Ngăn xếp sau xử lý | Kết quả |
|---:|:---:|---|---|
| 6 | `(` | `[(, 6]` | Push ngoặc mở. |
| 10 | `]` | `[(, 6]` | Đỉnh là `(`, không khớp với `]`; dừng và báo `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`. |

### Mẫu `([)]`

| Vị trí | Ký tự | Ngăn xếp sau xử lý | Kết quả |
|---:|:---:|---|---|
| 1 | `(` | `[(, 1]` | Push. |
| 2 | `[` | `[(, 1; [, 2]` | Push. |
| 3 | `)` | `[(, 1; [, 2]` | Đỉnh `[` không khớp `)`; dừng, báo `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`. |

## 4. Độ phức tạp và bộ nhớ

Với mẫu dài `n`, `check_template` xét mỗi ký tự tối đa một lần. Mỗi push/pop/peek của LinkedStack là O(1), nên thời gian là O(n). Stack dùng O(d) bộ nhớ với `d` là độ sâu ngoặc mở; tối đa O(n), đạt khi mẫu có nhiều ngoặc mở liên tiếp như `{[(` lặp lại trước khi đóng.

Chỉ đếm số ngoặc mở/đóng không thể xác nhận đúng thứ tự và loại cặp: `([)]` có số lượng mở/đóng cân bằng nhưng dấu `)` gặp `[` trên đỉnh stack nên sai. Stack cũng giữ vị trí từng dấu mở để nêu đúng vị trí lỗi và tìm ngoặc mở gần cuối còn chưa đóng.
