# Phân tích lỗi: cước giao theo khối lượng

## 1. Bảng tra chín kiện

| Khối lượng (g) | `bisect_right` | `bisect_left` | Cước mã hiện tại tính (đ) | Cước đúng (đ) |
|---:|---:|---:|---:|---:|
| 350 | 0 | 0 | 22000 | 22000 |
| 500 | 1 | 0 | 27000 | 22000 |
| 501 | 1 | 1 | 27000 | 27000 |
| 1000 | 2 | 1 | 33000 | 27000 |
| 2000 | 3 | 2 | 45000 | 33000 |
| 5000 | 4 | 3 | 60000 | 45000 |
| 7200 | 4 | 4 | 60000 | 60000 |
| 0 | 0 | 0 | 22000 | `Khối lượng không hợp lệ: 0` |
| -50 | 0 | 0 | 22000 | `Khối lượng không hợp lệ: -50` |

Hai cột chỉ số là kết quả tra trên `LIMITS = [500, 1000, 2000, 5000]`. Trước khi sửa, hàm lấy cước tại chỉ số `bisect_right`; các giá trị không dương vì thế vẫn rơi vào mức đầu.

## 2. Vì sao kiện 500 g lên mức trên

`bisect_right(LIMITS, 500)` trả về chỉ số 1 vì phép chèn đặt 500 **sau các phần tử bằng x**. Chỉ số 1 trỏ tới `FEES[1]`, tức 27000 đồng. Trong bảng cước này, 500 g phải thuộc mức thấp hơn; `bisect_left` chèn trước phần tử bằng ngưỡng nên trả chỉ số 0 và chọn `FEES[0]` (22000 đồng). Tương tự, các ngưỡng còn lại bị đẩy lên mức kế tiếp bởi `bisect_right`.

## 3. Vì sao một số ca kiểm thử không lộ lỗi

Với 350 g, không có phần tử bằng 350 trong `LIMITS`; cả hai hàm trả 0. Với 501 g, cả hai trả 1; với 7200 g, cả hai trả 4. Hai hàm chỉ khác nhau khi giá trị bằng một phần tử trong danh sách. Vì đợt trước chỉ thử giá trị nằm giữa các mức, nó không kiểm tra đúng biên và bỏ sót lỗi.

## 4. Chọn `bisect_left` hay `bisect_right`

Bảng này quy định mỗi khoảng kết thúc **đến ngưỡng, gồm cả ngưỡng**, nên giá trị bằng ngưỡng thuộc mức thấp hơn. Dùng `bisect_left` để chèn trước phần tử bằng ngưỡng và lấy chỉ số mức thấp hơn. Quy tắc chung: chọn hàm theo mức mà giá trị đúng bằng ngưỡng cần thuộc về. Nếu giá trị bằng ngưỡng bắt đầu mức kế tiếp thì dùng `bisect_right`.

## 5. Chặn khối lượng không dương

Thiếu điều kiện `if weight <= 0: return f"Khối lượng không hợp lệ: {weight}"`. Đặt điều kiện ngay đầu `shipping_fee`, trước phép tra `LIMITS`, để khối lượng lỗi không bị xếp vào mức cước đầu tiên.

## 6. Nếu đổi quy tắc thành “từ 500 g trở lên tính 27000 đồng”

Khi 500 g bắt đầu mức kế tiếp, dùng `bisect_right`. Khi đó kiện đúng 500 g có chỉ số 1 và tính 27000 đồng.

## 7. Độ phức tạp

Với k mức cước, tra cứu nhị phân bằng `bisect_left` tốn O(log k) thời gian; kiểm tra khối lượng không dương tốn O(1). Chuỗi `if … elif` k nhánh có thể phải xét lần lượt tới O(k) điều kiện trong trường hợp xấu nhất (với các nhánh sắp xếp tuyến tính). Cả hai cách dùng O(1) bộ nhớ phụ.

## 8. Bộ dữ liệu thử và kết quả chạy

Dữ liệu bao gồm từng ngưỡng, ngưỡng cộng 1 g, 1 g, 0 g và số âm. Mỗi dòng dưới đây là `weight -> expected | actual` sau khi sửa:

| Khối lượng (g) | Kết quả mong đợi | Kết quả sau khi sửa |
|---:|---|---|
| 500 | 22000 | 22000 |
| 501 | 27000 | 27000 |
| 1000 | 27000 | 27000 |
| 1001 | 33000 | 33000 |
| 2000 | 33000 | 33000 |
| 2001 | 45000 | 45000 |
| 5000 | 45000 | 45000 |
| 5001 | 60000 | 60000 |
| 1 | 22000 | 22000 |
| 0 | `Khối lượng không hợp lệ: 0` | `Khối lượng không hợp lệ: 0` |
| -1 | `Khối lượng không hợp lệ: -1` | `Khối lượng không hợp lệ: -1` |

Đã chạy `python tinh_cuoc.py`; chín dòng in ra đúng như yêu cầu. Đã chạy `pytest -q`; cả 4 test đều đạt.
