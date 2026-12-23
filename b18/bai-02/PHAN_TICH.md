# Phân tích và thiết kế — Pharmacity Expiry CLI

## Quy tắc dữ liệu

Mỗi lô có dạng `[mã lô, tên thuốc, hạn dùng]`. Mã được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa; ngày được giữ ở dạng `YYYY-MM-DD`, năm 2020–2040, tháng 01–12, ngày 01–31. Thứ tự ưu tiên là `(hạn dùng, mã lô)`.

## Input / Output

| Chức năng | Input | Output thường | Lỗi / trường hợp biên |
|---|---|---|---|
| 1. Xem lô | Chọn `1` | In toàn bộ lô theo hạn tăng dần, cùng hạn theo mã | Kho rỗng thì không có dòng lô |
| 2. Nhập lô | Mã, tên thuốc, hạn | Thêm cuối kho, in `Đã nhập lô <mã>` | Mã rỗng: `Mã lô không được để trống`; trùng bất kể hoa thường: `Mã lô đã có: <mã>`; tên rỗng: `Tên thuốc không được để trống`; ngày sai: `Ngày phải có dạng YYYY-MM-DD hợp lệ`. Lỗi không thay đổi kho. |
| 3. Xuất lô | Chọn `3` | Lấy và in lô có hạn sớm nhất; cùng hạn chọn mã nhỏ hơn | Kho rỗng: `Kho trống` |
| 4. Lô hết hạn | Ngày kiểm tra | In các lô có hạn **trước** ngày đó, theo thứ tự hạn và mã | Ngày sai in lỗi ngày; lô đúng ngày kiểm tra chưa hết hạn; không có kết quả in `Không có lô hết hạn`. |
| 5. Thoát | Chọn `5` | In số lô còn trong kho và kết thúc | — |

Các ngày `2027-1-10`, `10/01/2027`, tháng 13, ngày 32, năm 2019, chữ và chuỗi rỗng đều không hợp lệ. Mã `l02` trùng `L02` và báo `Mã lô đã có: L02`; kho được giữ nguyên. Hai lô đồng hạn được xếp theo mã, vì vậy mã nhỏ hơn cũng được xuất trước.

## Luồng chương trình

1. Khởi tạo kho bằng `make_lots()`.
2. Lặp: in menu, đọc chức năng, gọi hàm nghiệp vụ tương ứng.
3. Bắt `ValueError` và in `Lỗi: <thông báo>`; tiếp tục vòng lặp.
4. Xem, xuất và lọc lô theo thứ tự hạn. Xuất lấy lô khỏi kho; lọc hết hạn không xóa lô.
5. Dừng khi chọn 5.

## So sánh ngày và Insertion sort

Với dạng `YYYY-MM-DD`, các thành phần lớn đến nhỏ được viết theo thứ tự năm, tháng, ngày và có số chữ số cố định. Do đó thứ tự từ điển của chuỗi cũng là thứ tự thời gian: `2026-12-01` đứng trước `2027-03-15`. Với `DD/MM/YYYY`, thứ tự chuỗi ưu tiên ngày trước; ví dụ `01/12/2026` đứng trước `15/03/2026` khi so chuỗi, dù ngày 1 tháng 12 năm 2026 thực tế muộn hơn ngày 15 tháng 3 năm 2026.

Insertion sort làm việc trên bản sao từng lô. Ở bước `i`, giữ lô hiện tại, dịch các lô đứng trước có khóa `(hạn, mã)` lớn hơn sang phải, rồi chèn lô hiện tại vào khoảng trống.

Ví dụ chạy tay với mẫu, viết gọn `mã:hạn`:

- Ban đầu: `[L01:2027-03-15, L02:2026-11-30, L03:2027-01-10, L04:2026-08-05]`
- B1, chèn L02: `[L02:2026-11-30, L01:2027-03-15, L03:2027-01-10, L04:2026-08-05]`
- B2, chèn L03: `[L02:2026-11-30, L03:2027-01-10, L01:2027-03-15, L04:2026-08-05]`
- B3, chèn L04: `[L04:2026-08-05, L02:2026-11-30, L03:2027-01-10, L01:2027-03-15]`

Lưu đồ:

```text
[Bắt đầu] -> [chép từng lô] -> [i = 1]
                                  |
                            i < n? --không--> [trả bản sao] -> [Kết thúc]
                                  | có
                    [giữ current = rows[i], j = i - 1]
                                  |
                       j >= 0 và key[j] > key[current]?
                         | có                    | không
              [dịch rows[j] sang phải; j--]      [chèn current tại j+1]
                         |                         |
                         └──── quay lại ───────────┘
                                  |
                               [i++] -> quay lại kiểm tra i < n
```

Gọi `C` là số phép so sánh khóa. Nếu danh sách đã xếp, mỗi lượt chỉ so sánh một lần: `C = n - 1`. Với 3.001 lô gồm 3.000 lô đã xếp và một lô mới nhỏ nhất đặt cuối, các lô trước lần lượt bị so sánh và dịch chuyển; có 3.000 so sánh và 3.000 lần dịch. Nếu xếp ngược, lượt i cần i so sánh, tổng là `1 + 2 + ... + (n-1) = n(n-1)/2` (với 3.001 lô là 4.501.500). Vì vậy Insertion sort hợp với dữ liệu gần xếp nhưng trường hợp ngược vẫn có chi phí bậc hai.
