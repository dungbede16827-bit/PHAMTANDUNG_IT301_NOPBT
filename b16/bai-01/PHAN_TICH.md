# Phân tích và thiết kế: WinMart Member Points CLI

## 1. Input / Output

Mọi thao tác nhận số điện thoại dạng chuỗi, chuẩn hóa bằng cách bỏ khoảng trắng và dấu chấm, rồi kiểm tra đúng 10 chữ số và bắt đầu bằng `0`. Các lỗi nghiệp vụ được ném thành `ValueError`; CLI in `Lỗi: ` kèm đúng nội dung và tiếp tục vòng lặp.

| Chức năng | Input | Trường hợp thường | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Tra điểm | Số điện thoại | Trả/in điểm tương ứng; ví dụ `0912 345 678` → thành viên `0912345678`: 120 điểm. | Sai độ dài, ký tự không phải số hoặc không bắt đầu `0` → `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; hợp lệ nhưng không tồn tại → `Không có thành viên <số đã chuẩn hóa>`. Số có khoảng trắng/dấu chấm vẫn tra cùng một thẻ. |
| 2. Đăng ký | Số điện thoại | Thêm khóa đã chuẩn hóa với 0 điểm; in `Đã đăng ký <số>, điểm: 0`. | Sai định dạng → lỗi số điện thoại; khóa đã tồn tại dù viết cách khác → `Số điện thoại đã là thành viên`. |
| 3. Tích điểm | Số điện thoại, số tiền dạng chuỗi | Hóa đơn nguyên ≥ 1.000; cộng `số tiền // 1000` điểm, in số điểm cộng và tổng mới. | Sai số điện thoại/không có thẻ như chức năng 1; tiền âm, dưới 1.000, thập phân, chữ hoặc rỗng → `Số tiền phải là số nguyên từ 1000 trở lên`. Lỗi không đổi điểm. Thẻ đã hủy được coi là không tồn tại. |
| 4. Đổi điểm | Số điện thoại, số điểm dạng chuỗi | Số nguyên dương không vượt quá điểm hiện có; trừ điểm và in số còn lại. | Sai số điện thoại/không có thẻ; 0, âm, thập phân, chữ hoặc rỗng → `Số điểm đổi phải là số nguyên dương`; vượt điểm hiện có → `Không đủ điểm (hiện có <điểm>)`. Lỗi không đổi điểm. |
| 5. Hủy thẻ | Số điện thoại | Xóa khóa khỏi dict; in số thẻ và điểm bị hủy. | Số sai định dạng → lỗi số điện thoại; thẻ không tồn tại hoặc đã hủy → `Không có thành viên <số>`. |
| 6. Thoát | Lựa chọn `6` | In `Đang có <số thành viên> thành viên. Tạm biệt!` và kết thúc. | Lựa chọn ngoài `1`–`6` → in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi hiện lại menu. |

## 2. Luồng chương trình

1. Tạo dict thành viên mẫu bằng `make_members()`.
2. In menu và đọc lựa chọn.
3. Nếu chọn 6, in số thành viên hiện có và thoát.
4. Với lựa chọn 1–5, đọc dữ liệu cần thiết và gọi hàm nghiệp vụ. Hàm nghiệp vụ không nhập/xuất; nó kiểm tra, cập nhật dict nếu hợp lệ, rồi trả kết quả.
5. Nếu nghiệp vụ ném `ValueError`, CLI in `Lỗi: <nội dung>`; mọi lỗi thao tác đều quay về menu.
6. Lựa chọn không hợp lệ cũng quay về menu.

Mã giả:

```text
members = make_members()
lặp:
    in menu
    choice = đọc lựa chọn
    nếu choice là 6: in len(members); dừng
    thử:
        đọc dữ liệu phù hợp và gọi nghiệp vụ tương ứng
        in kết quả
    nếu ValueError: in "Lỗi: " + nội dung lỗi
```

## 3. Dict hay list

Dict tra theo khóa trung bình `O(1)` mỗi lần; trong trường hợp xấu do va chạm hash có thể là `O(n)`. List cần duyệt tuyến tính, nên tra cứu là `O(n)`.

Với 200.000 thành viên và 100.000 lần tra:

- List: trung bình khoảng 100.000 so sánh mỗi lượt nếu vị trí cần tìm phân bố đều, tức khoảng **10 tỷ so sánh**; trường hợp xấu khoảng 20 tỷ.
- Dict: trung bình khoảng một lần truy cập khóa mỗi lượt, tức khoảng **100.000 lượt tra hash** (và một số ít thao tác kiểm tra va chạm), không phải 10 tỷ so sánh.

Vì vậy dict phù hợp với quầy cần tra cứu thường xuyên trên tập dữ liệu lớn.

## 4. Chuẩn hóa số điện thoại

Phải chuẩn hóa trước khi kiểm tra và tra dict để mọi cách viết tương đương có cùng khóa: `0912 345 678`, `0912.345.678` và `0912345678` đều thành `0912345678`. Nếu bỏ chuẩn hóa, dict xem chúng là các chuỗi khóa khác nhau; tra có thể báo không tìm thấy thẻ, còn đăng ký có thể tạo thêm thẻ trùng cho cùng một số điện thoại. Chuẩn hóa cũng phải được dùng nhất quán khi đăng ký, tích, đổi, tra và hủy.
