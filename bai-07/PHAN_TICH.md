# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay `balance_after(10000000, 6, 3)` bản cũ

| `years` | Kết quả trả về | Tiền dùng để tính lãi trong tầng này |
|---:|---:|---:|
| 1 | 10.600.000 | `principal` = 10.000.000; lãi 600.000 |
| 2 | 11.200.000 | Vẫn `principal` = 10.000.000; lãi 600.000 |
| 3 | 11.800.000 | Vẫn `principal` = 10.000.000; lãi 600.000 |

Năm 1 đúng tình cờ vì số dư đầu năm cũng chính là `principal`. Các năm tiếp theo phải tính lãi trên số dư năm trước. Phần ghép đúng là lấy `previous_balance = balance_after(principal, rate, years - 1)`, rồi trả `previous_balance + previous_balance * rate // 100`. Với 10.000.000đ và 6%, số dư lần lượt là 10.600.000đ, 11.236.000đ, 11.910.160đ.

## 2. `years = 0` và trường hợp cơ sở

Bản cũ chỉ dừng tại `years == 1`. Với `years == 0`, lời gọi kế tiếp là `balance_after(principal, rate, -1)`, rồi -2, -3... nên cuối cùng `RecursionError`. Đầu vào hợp lệ nhỏ nhất là 0 năm; trường hợp cơ sở phải là `if years == 0: return principal`.

## 3. Chạy tay `history(10000000, 6, 2)` bản cũ

`history(..., 0)` trả `[10000000]`. Tầng `years == 1` gọi `.append(...)` trên list, nhưng `append` sửa list tại chỗ và trả `None`; vì vậy tầng `years == 1` trả `None`. Khi tầng `years == 2` nhận kết quả đó và gọi `.append(...)`, phát sinh `AttributeError` vì `None` không có phương thức `append`.

Bản sửa lấy số dư cuối danh sách con (`balances[-1]`), tính lãi của năm kế tiếp trên số đó, append số dư mới rồi `return balances`. Hàm `history` không gọi `balance_after` ở từng tầng; nó dùng số dư vừa tính của tầng trước. Với n năm, có n + 1 lời gọi `history` (tính cả cơ sở), và đúng n lần tính lãi. Nếu mỗi tầng gọi `balance_after(..., years)` để tính phần tử mới, các phép tính đó tự đệ quy lặp lại: tổng số lời gọi `balance_after` là 1 + 2 + ... + n = n(n + 1)/2, thay vì n lần tính lãi tuần tự.

## 4. Làm tròn xuống từng năm

Lãi được làm tròn xuống và nhập vào vốn mỗi năm, vì vậy phần lẻ bị bỏ đi ở năm đó và không thể sinh lãi ở các năm sau. Tính lãi kép chính xác rồi chỉ làm tròn cuối kỳ giữ lại phần lẻ qua các năm, có thể cho số dư khác.

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Tính chính xác rồi làm tròn cuối |
|---:|---:|---:|---:|---:|
| 999đ | 7% | 2 | 1.142đ | 1.143đ |

Từng năm: năm 1 lãi `999 * 7 // 100 = 69`, số dư 1.068; năm 2 lãi `1.068 * 7 // 100 = 74`, số dư 1.142. Nếu giữ phần lẻ và chỉ làm tròn cuối: `999 * 1.07 * 1.07 = 1.143,0459`, làm tròn xuống được 1.143đ.
