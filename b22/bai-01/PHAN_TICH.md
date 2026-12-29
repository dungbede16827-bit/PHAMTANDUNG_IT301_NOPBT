# Phân tích và thiết kế: PNJ Stock Lookup CLI

## 1. Input / Output

| Chức năng | Input | Output thường | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem kho | Lựa chọn `1`; danh sách `items` | Mỗi sản phẩm một dòng `vị trí. mã | tên`, vị trí từ 0 | Kho rỗng thì không có dòng sản phẩm; menu vẫn hiện lại |
| 2. Tra mã | Lựa chọn `2`, mã PNJ và 4 chữ số, không phân biệt hoa thường | Dòng tìm thấy có mã chuẩn hóa, tên, vị trí và số lần xét | Mã không tồn tại thì in `Không có <mã> (<k> lần xét)`; kho rỗng trả `(None, 0)`; mã sai định dạng in `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` |
| 3. Thêm | Lựa chọn `3`, mã và tên | Chèn theo thứ tự mã, in `Đã thêm <mã> ở vị trí <i>` | Chèn đầu/cuối đúng vị trí; mã trùng báo `Lỗi: Mã sản phẩm đã có: <mã>`; tên rỗng hoặc dài hơn 30 ký tự báo lỗi tên; lỗi không làm đổi kho |
| 4. Thoát | Lựa chọn `4` | `Kho có <n> sản phẩm. Tạm biệt!` rồi kết thúc | `n` phản ánh số sản phẩm sau các lần thêm thành công |
| Lựa chọn khác | Chuỗi không phải `1`–`4` | Báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi hiện menu lại | Không kết thúc chương trình |

Mã được bỏ khoảng trắng đầu/cuối và chuyển thành chữ hoa trước khi dùng. Tên cũng được bỏ khoảng trắng đầu/cuối và phải dài 1–30 ký tự sau khi bỏ khoảng trắng. Các hàm nghiệp vụ chỉ trả kết quả hoặc ném `ValueError`; việc nhập và in thuộc về `main.py`.

## 2. Luồng chương trình

1. Tạo kho bằng `make_stock()`.
2. Hiện menu và nhận lựa chọn.
3. Nếu chọn xem kho, duyệt các cặp để in vị trí, mã và tên.
4. Nếu chọn tra mã, chuẩn hóa mã, tìm nhị phân; in kết quả cùng số lần xét.
5. Nếu chọn thêm, kiểm tra mã, tìm vị trí chèn, kiểm tra trùng và tên, rồi chèn vào đúng vị trí.
6. Lỗi dữ liệu được in sau `Lỗi:`; vòng menu tiếp tục.
7. Nếu chọn thoát (hoặc đầu vào đóng), in số sản phẩm hiện có và kết thúc.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

### Giải thuật tìm mã

- **B1.** Đặt `lo = 0`, `hi = len(items) - 1`, `checks = 0`.
- **B2.** Trong khi `lo <= hi`, tính `mid = (lo + hi) // 2`.
- **B3.** Tăng `checks` một lần vì so mã cần tìm với `items[mid][0]`.
- **B4.** Nếu hai mã bằng nhau, trả `(mid, checks)`.
- **B5.** Nếu mã ở giữa nhỏ hơn mã cần tìm, bỏ nửa trái bằng `lo = mid + 1`; nếu lớn hơn, bỏ nửa phải bằng `hi = mid - 1`.
- **B6.** Khi đoạn tìm kiếm rỗng (`lo > hi`), trả `(None, checks)`.

### Lưu đồ dạng chữ

```text
[Bắt đầu]
    |
[lo=0, hi=n-1, checks=0]
    |
  lo <= hi? ---- không ----> [Trả None, checks] --> [Kết thúc]
    | có
    v
[mid=(lo+hi)//2; checks += 1]
    |
[items[mid].mã == mã cần tìm?] -- có --> [Trả mid, checks] --> [Kết thúc]
    | không
    v
[items[mid].mã < mã cần tìm?]
    | có                         | không
[lo=mid+1]                  [hi=mid-1]
    |                            |
    +---------- quay lại kiểm tra lo <= hi --------+
```

### Chạy tay trên kho mẫu

Kho có chỉ số `0..6`: `PNJ1003`, `PNJ1008`, `PNJ1012`, `PNJ1017`, `PNJ1021`, `PNJ1026`, `PNJ1030`.

| Mã cần tìm | Lần | `lo` | `hi` | `mid` | So sánh / bước tiếp |
|---|---:|---:|---:|---:|---|
| PNJ1003 | 1 | 0 | 6 | 3 | `PNJ1017` lớn hơn; `hi = 2` |
| PNJ1003 | 2 | 0 | 2 | 1 | `PNJ1008` lớn hơn; `hi = 0` |
| PNJ1003 | 3 | 0 | 0 | 0 | Bằng `PNJ1003`; trả vị trí 0, 3 lần xét |
| PNJ1030 | 1 | 0 | 6 | 3 | `PNJ1017` nhỏ hơn; `lo = 4` |
| PNJ1030 | 2 | 4 | 6 | 5 | `PNJ1026` nhỏ hơn; `lo = 6` |
| PNJ1030 | 3 | 6 | 6 | 6 | Bằng `PNJ1030`; trả vị trí 6, 3 lần xét |
| PNJ1020 | 1 | 0 | 6 | 3 | `PNJ1017` nhỏ hơn; `lo = 4` |
| PNJ1020 | 2 | 4 | 6 | 5 | `PNJ1026` lớn hơn; `hi = 4` |
| PNJ1020 | 3 | 4 | 4 | 4 | `PNJ1021` lớn hơn; `hi = 3`, dừng và trả không có |

## 4. Vì sao dùng `lo <= hi`; vì sao vòng lặp dừng

`lo` và `hi` là hai đầu đóng của đoạn còn cần xét. Khi `lo == hi`, đoạn vẫn chứa đúng một phần tử, nên phải xét phần tử đó. Với mã `PNJ1003`, các khoảng lần lượt là `[0,6]`, `[0,2]`, `[0,0]`; điều kiện `lo < hi` dừng trước khi xét vị trí 0 và báo sai. Điều tương tự có thể bỏ sót mã cuối nếu phần tử cuối còn lại duy nhất.

Mỗi lần lặp hoặc trả kết quả, hoặc giảm kích thước đoạn ít nhất một nửa: cập nhật `lo = mid + 1` hay `hi = mid - 1`. Đoạn hữu hạn nên cuối cùng `lo > hi`; vòng lặp không thể chạy mãi. Với kho rỗng, ngay từ đầu `hi = -1`, vì vậy không có lần xét nào.

## 5. Số lần xét nhiều nhất và Big-O

Với `n` mã, tìm kiếm nhị phân xét nhiều nhất `floor(log2(n)) + 1` phần tử khi `n > 0`, tương đương `ceil(log2(n + 1))`; kho rỗng có 0 lần xét. Với 9.000 mã, tối đa 14 lần xét.

- Tra cứu: thời gian `O(log n)`, bộ nhớ phụ `O(1)`.
- Thêm sản phẩm: tìm vị trí bằng tìm kiếm nhị phân mất `O(log n)`; dịch các phần tử để chèn vào list mất `O(n)` trong trường hợp xấu nhất. Tổng thời gian là `O(n)`, bộ nhớ phụ ngoài phần tử mới là `O(1)`.
