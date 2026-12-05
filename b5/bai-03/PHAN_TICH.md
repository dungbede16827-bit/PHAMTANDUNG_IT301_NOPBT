# Phân tích và thiết kế: J&T Waybill Check CLI

## 1. Input / Output

| Chức năng | Input | Kết quả thường | Trường hợp đặc biệt / lỗi |
|---|---|---|---|
| 1.1 Kiểm tra mã | Chuỗi mã vận đơn | `Mã <mã chuẩn hóa> hợp lệ.` hoặc `Mã <mã chuẩn hóa> sai chữ số kiểm tra.` | Bỏ khoảng trắng và dấu gạch ngang, chuyển chữ thường thành hoa. Sai dạng in `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số` |
| 1.2 Tính chữ số kiểm tra | Chính xác 9 chữ số đầu | In `Mã đầy đủ: JT<9 số><chữ số kiểm tra>` | Sai số lượng hoặc có ký tự không phải chữ số: `Lỗi: Cần đúng 9 chữ số` |
| 2. Nhận đơn | Mã và tên người nhận | Chuẩn hóa mã, xác minh Luhn, rồi thêm và in `Đã nhận <mã> cho <tên>. Có <n> đơn.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai checksum: `Lỗi: Mã vận đơn sai chữ số kiểm tra`; trùng: `Lỗi: Mã <MÃ> đã được nhận`; thiếu tên: `Lỗi: Người nhận không được để trống`. Không thêm đơn khi lỗi |
| 3. Kiểm tra lô | Các mã phân cách bằng dấu phẩy | In `Hợp lệ <a>/<n> mã.`; nếu có mã sai, in thêm `Mã sai: ...` theo thứ tự đầu vào | Lô rỗng cho `Hợp lệ 0/0 mã.` và không in dòng `Mã sai` |
| 4. Xem đơn | Không có | In các mã và người nhận đã nhận theo thứ tự | Không có đơn thì báo `Chưa có đơn nào.` |
| 5. Thoát | Lựa chọn `5` | `Đã đóng ca nhận hàng. Tạm biệt!` | — |
| Menu phụ | `1` hoặc `2` | Vào thao tác tương ứng | Lựa chọn khác: `Lựa chọn không hợp lệ.` |
| Menu chính | Lựa chọn `1`–`5` | Chạy chức năng tương ứng | Lựa chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Sao chép ba đơn mẫu bằng `make_parcels()`.
2. Hiện menu chính và nhận một lựa chọn. Lựa chọn sai báo lỗi và trở lại menu.
3. Với chức năng 1, hiện menu phụ. Kiểm tra mã bằng `normalize` rồi `is_valid`; hoặc kiểm tra 9 chữ số và ghép chữ số do `check_digit` tính ra.
4. Với chức năng 2, gọi `receive`: chuẩn hóa, kiểm checksum, kiểm tên và mã trùng, cuối cùng mới thêm đơn. Bắt lỗi nghiệp vụ, in thông báo và tiếp tục chạy.
5. Với chức năng 3, tách chuỗi ở dấu phẩy, gọi `invalid_codes`, rồi in số hợp lệ và danh sách sai nếu danh sách đó không rỗng.
6. Với chức năng 4, in danh sách đơn đã nhận. Với chức năng 5, in lời kết thúc và thoát.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `clean(text)` | Chuỗi rỗng trả `""` | Xử lý ký tự đầu: bỏ nếu là khoảng trắng/gạch ngang, nếu khác thì chuyển hoa; nối với kết quả `clean(text[1:])` | Mỗi lời gọi bỏ một ký tự nên độ dài giảm đến 0 |
| `luhn_sum(digits, double)` | Chuỗi rỗng trả `0` | Lấy chữ số cuối, gấp đôi nếu cờ yêu cầu, trừ 9 nếu trên 9; cộng với lời gọi trên phần còn lại và đảo cờ | Mỗi lời gọi bỏ chữ số cuối, cuối cùng còn chuỗi rỗng |
| `invalid_codes(codes)` | List rỗng trả `[]` | Kiểm tra mã đầu, thêm mã gốc đã trim vào kết quả nếu sai, nối với kết quả đệ quy trên `codes[1:]` | Mỗi lần bỏ phần tử đầu, hữu hạn phần tử nên cuối cùng list rỗng |

Chạy tay `luhn_sum("8402193752", False)`, đọc các chữ số từ phải sang trái:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---:|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có: 10, trừ 9 | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có: 16, trừ 9 | 7 |
| **Tổng** | | | **40** |

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Ở chuỗi dài `n`, các lát cắt sao chép lần lượt `n-1`, `n-2`, ..., `1`, rồi đến chuỗi rỗng. Tổng ký tự được chép là `(n-1) + (n-2) + ... + 1 = n(n-1)/2`, tức **O(n²)** thời gian và lượng ký tự sao chép. Độ sâu lời gọi cũng là O(n), do đó chuỗi rất dài có thể chạm giới hạn đệ quy của Python.
