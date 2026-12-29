# Phân tích và thiết kế: Nguyễn Kim Price Filter CLI

## 1. Input / Output

| Chức năng | Input | Output thường | Bẫy và lỗi |
|---|---|---|---|
| 1. Xem danh mục | Chọn `1` | Các dòng `vị trí. mã | tên | giáđ`, đánh số từ 1, sau đó `Có <n> sản phẩm` | Danh mục rỗng in `Có 0 sản phẩm` |
| 2. Lọc theo giá | Chọn `2`, rồi chọn loại lọc 1–4 | Lọc đoạn đóng `[từ, đến]`, giá `< mức`, hoặc giá `>= mức`; mọi danh sách kết thúc bằng tổng | Giá bằng hai đầu được tính; khoảng ngược báo `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; khoảng hợp lệ nhưng không khớp in `Có 0 sản phẩm`; lựa chọn phụ sai báo `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý ngân sách | Chọn `3`, nhập ngân sách | In sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách | Ngân sách thấp hơn mọi giá thì gợi ý vừa túi tiền là `không có`; cao hơn hoặc bằng giá cao nhất thì gợi ý vượt ngân sách là `không có`; danh mục rỗng thì cả hai không có |
| 4. Thêm sản phẩm | Giá, mã `NK` + 4 chữ số, tên 1–40 ký tự | Chèn theo `(giá, mã)` và in `Đã thêm <mã> ở vị trí <i>` (vị trí từ 1) | Mã trùng báo lỗi; tên sai, mã sai, giá sai đều không cập nhật danh mục hoặc tập mã; cùng giá thì mã quyết định thứ tự |
| 5. Thoát | Chọn `5` | `Danh mục có <n> sản phẩm. Tạm biệt!` | Số lượng tính cả sản phẩm thêm thành công |

Giá đầu vào chấp nhận chữ số thuần hoặc dấu chấm phân nhóm như `3.990.000`; hàm `check_price` đổi thành số nguyên. Lỗi giá có nội dung `Giá phải là số nguyên từ 0 đến 200000000`. Hàm nghiệp vụ không nhập hoặc in; `main.py` xử lý giao tiếp và in lỗi sau `Lỗi:`.

## 2. Luồng chương trình

1. Tạo danh mục đã xếp theo `(giá, mã)` và tập mã hiện có.
2. Hiện menu chính, nhận lựa chọn.
3. Xem danh mục: in từng dòng và tổng số.
4. Lọc giá: hiện menu phụ. Chuyển giá nhập thành số nguyên, gọi hàm lọc tương ứng rồi in kết quả và tổng. Lựa chọn `4` quay về menu chính.
5. Gợi ý: tìm ranh giới giá ngân sách bằng `bisect_left`, lấy phần tử liền trước và tại ranh giới.
6. Thêm: xác thực giá, mã, trùng lặp và tên; tìm vị trí theo `(giá, mã)`, chèn và cập nhật tập mã.
7. Khi nhập sai, in lỗi và tiếp tục menu; lựa chọn thoát in số lượng cuối cùng rồi kết thúc.

## 3. Mốc `bisect_left` và lát cắt

Danh mục mẫu theo chỉ số 0:

| Chỉ số | Giá | Mã |
|---:|---:|---|
| 0 | 2.490.000 | NK1007 |
| 1 | 3.990.000 | NK1002 |
| 2 | 3.990.000 | NK1005 |
| 3 | 6.490.000 | NK1001 |
| 4 | 8.990.000 | NK1004 |
| 5 | 8.990.000 | NK1008 |
| 6 | 12.990.000 | NK1003 |
| 7 | 24.990.000 | NK1006 |

`bisect_left(catalog, (giá,))` tìm chỉ số đầu tiên có giá không nhỏ hơn mốc. Tuple `(giá,)` đứng trước mọi tuple sản phẩm `(giá, mã, tên)` cùng giá vì tuple ngắn hơn là tiền tố và được xếp trước tuple dài hơn. Vì vậy mốc này đứng trước nhóm sản phẩm cùng giá, bất kể mã.

| Mốc tìm | Giá trị tuple mốc | Vị trí `bisect_left` | Ý nghĩa |
|---:|---|---:|---|
| 3.990.000 | `(3990000,)` | 1 | Phần tử đầu tiên giá >= 3.990.000 |
| 4.000.000 | `(4000000,)` | 3 | Nằm sau cả hai sản phẩm giá 3.990.000 |
| 8.990.000 | `(8990000,)` | 4 | Đầu nhóm hai sản phẩm giá 8.990.000 |
| 9.000.000 | `(9000000,)` | 6 | Nằm sau cả hai sản phẩm giá 8.990.000 |

Các lát cắt được tạo như sau:

- Khoảng đóng `[low, high]`: `catalog[bisect_left((low,)):bisect_left((high + 1,))]`. `high + 1` là mốc nguyên đầu tiên lớn hơn `high`, nên lát cắt chứa tất cả sản phẩm giá bằng `high`.
- Dưới `price`: `catalog[:bisect_left((price,))]`.
- Từ `price` trở lên: `catalog[bisect_left((price,)):]`.

Không dùng `bisect_right(catalog, (high,))` làm đầu lát cắt. Mốc `(high,)` không bằng tuple sản phẩm nào; do là tiền tố ngắn hơn, nó xếp trước mọi tuple có giá đúng `high`. Vì vậy `bisect_right` với mốc này cũng cho vị trí trước nhóm giá bằng `high`, loại nhầm các sản phẩm ở đầu trên. Mốc `(high + 1,)` với `bisect_left` đặt điểm cắt sau toàn bộ nhóm giá `high`.

## 4. Gợi ý và thêm sản phẩm

Với ngân sách `budget`, tìm `split = bisect_left(catalog, (budget + 1,))`. Phần tử `split - 1` (nếu tồn tại) là sản phẩm đắt nhất có giá `<= budget`; phần tử `split` (nếu tồn tại) là sản phẩm rẻ nhất có giá `> budget`. Dùng `budget + 1` bao gồm toàn bộ sản phẩm đúng bằng ngân sách trong nhóm vừa túi tiền.

Khi thêm sản phẩm, kiểm tra mã qua tập `codes`; sau đó dùng `bisect_left(catalog, (price, code))` để tìm chỗ chèn. Mốc hai trường đứng trước sản phẩm cùng giá có mã bằng hoặc lớn hơn nó, nên mã mới được chèn đúng thứ tự mã trong nhóm giá. Chỉ sau khi mọi kiểm tra hợp lệ mới sửa danh mục và tập mã.

## 5. Độ phức tạp

- Tìm ranh giới cho lọc hoặc gợi ý: `O(log n)` phép so sánh nhờ bisect.
- Lọc trả về lát cắt: ngoài `O(log n)` tìm mốc, việc tạo list kết quả tốn `O(k)` thời gian và bộ nhớ, với `k` là số sản phẩm trả về. Trường hợp xấu nhất `k = n`, tổng là `O(n)`.
- Gợi ý: `O(log n)` thời gian và `O(1)` bộ nhớ phụ.
- Thêm sản phẩm: tìm vị trí `O(log n)`, kiểm tra tập mã trung bình `O(1)`, chèn list cần dịch tối đa `n` phần tử nên `O(n)` thời gian; tổng `O(n)`. Bộ nhớ phụ `O(1)` ngoài tuple sản phẩm mới.
