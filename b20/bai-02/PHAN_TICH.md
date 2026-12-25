# Phân tích và thiết kế: Co.opmart Promo Board CLI

## 1. Input / Output

| Chức năng | Input | Kết quả thường | Trường hợp biên và lỗi |
|---|---|---|---|
| Xem bảng giá | Không có; đọc bảng hiện tại | In list mới theo giá tăng; cùng giá theo tên, đánh số từ 1 | Danh sách gốc vẫn nguyên thứ tự gửi ngành hàng; danh sách rỗng thì không có dòng sản phẩm |
| Thêm sản phẩm | Tên, chuỗi giá | Cắt khoảng trắng tên, thêm cuối bảng gốc, in `Đã thêm <tên>` | Tên rỗng: `Lỗi: Tên sản phẩm không được để trống`; tên trùng không phân biệt hoa thường: `Lỗi: Sản phẩm đã có: <tên đã nhập sau trim>`; giá rỗng/chữ/thập phân/âm/ngoài 1000..5000000: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`. Lỗi không thêm gì |
| Đổi giá | Tên, chuỗi giá mới | Cập nhật giá tại chỗ, in `Đã đổi giá <tên lưu>: <cũ> -> <mới>` | Tên không tìm thấy: `Lỗi: Không có sản phẩm <tên đã trim>`; giá sai theo quy tắc trên: báo lỗi và không đổi giá |
| Xem k rẻ nhất | Chuỗi k | Với 1 ≤ k ≤ số lượng, in k dòng đầu của kết quả Merge sort | 0, âm, chữ, rỗng, số thập phân hoặc k lớn hơn n: `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| Thoát | Chọn 5 | In `Đang có <n> sản phẩm. Tạm biệt!` rồi kết thúc | Lựa chọn menu khác 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục |

Giá hợp lệ là số nguyên trong đoạn đóng [1000, 5000000]. Tên so sánh bằng `casefold()` sau khi bỏ khoảng trắng đầu/cuối. Các hàm nghiệp vụ chỉ trả kết quả hoặc ném `ValueError`, không đọc/ghi màn hình.

## 2. Luồng chương trình

1. Tạo bảng gốc bằng `make_items()` theo thứ tự ngành hàng gửi.
2. In menu, đọc lựa chọn; lặp lại cho đến lựa chọn 5.
3. Lựa chọn 1 gọi Merge sort và chỉ in list kết quả mới.
4. Lựa chọn 2/3 đọc tên và giá, gọi hàm nghiệp vụ; nếu có `ValueError`, in `Lỗi: <nội dung>` và quay lại menu.
5. Lựa chọn 4 đọc k, gọi `cheapest`; lỗi cũng quay lại menu.
6. Lựa chọn 5 in số mặt hàng đang có và kết thúc.

Mã giả:

```text
items = make_items()
lặp:
    in menu; đọc choice
    nếu choice == 1: in merge_sort_items(items)
    nếu choice == 2: đọc name, price; add_item; in xác nhận
    nếu choice == 3: đọc name, price; update_price; in giá cũ/mới
    nếu choice == 4: đọc k; in cheapest(items, k)
    nếu choice == 5: in len(items); dừng
    nếu thao tác dữ liệu ném ValueError: in "Lỗi: " + nội dung
    nếu choice khác: in thông báo lựa chọn không hợp lệ
```

## 3. Merge sort: các bước, lưu đồ và cây 6 sản phẩm

Các bước giải thuật:

- **B1 – Cơ sở:** nếu độ dài 0 hoặc 1, trả `list(items)`. Như vậy ngay cả list một phần tử cũng là bản sao.
- **B2 – Chia:** lấy `middle = len(items) // 2`; tạo hai lát `items[:middle]` và `items[middle:]`.
- **B3 – Đệ quy:** gọi `merge_sort_items` cho nửa trái và nửa phải.
- **B4 – Hai nửa đã xếp:** mỗi lời gọi con trả về list có thứ tự theo `(giá, tên.casefold())`.
- **B5 – Trộn:** so phần tử đầu chưa dùng của hai nửa bằng `comes_first`, chuyển phần tử đứng trước vào list mới; nối phần đuôi còn lại.

Lưu đồ dạng chữ:

```text
        [Nhận items]
              |
       {len(items) <= 1?}
          / Có      \ Không
 [Trả list(items)]  [middle = len // 2]
                       |
             [Cắt trái và phải]
                       |
            [Đệ quy sort hai nửa]
                       |
           [Trộn theo giá rồi tên]
                       |
                [Trả list mới]
```

Cây chia và thứ tự trộn (viết tắt `S` Sữa, `G` Gạo, `N` Nước mắm, `D` Dầu, `M` Mì, `B` Bánh quy):

```text
                         [S,G,N,D,M,B]
                    /                     \
              [S,G,N]                   [D,M,B]
              /     \                    /     \
            [S,G]   [N]                [D,M]   [B]
            /  \                       /  \
          [S]  [G]                   [D]  [M]

Trộn đáy:       [S]+[G] -> [S,G]       [D]+[M] -> [D,M]
Trộn tầng giữa: [S,G]+[N] -> [S,N,G]   [D,M]+[B] -> [B,D,M]
Trộn gốc:       [S,N,G]+[B,D,M] -> [S,B,N,D,M,G]
```

List cuối tương ứng: Sữa tươi 1L 32000; Bánh quy 39000; Nước mắm 500ml 39000; Dầu ăn 1L 52000; Mì gói thùng 105000; Gạo ST25 5kg 165000.

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Có điều kiện dừng chưa?** Có: độ dài không quá 1 thì trả bản sao, không gọi sâu hơn.
2. **Mỗi lần gọi có tiến gần điều kiện dừng không?** Có: mỗi nửa có độ dài nhỏ hơn với n > 1 vì chia tại `n // 2`.
3. **Có ghép kết quả lời gọi con để giải bài toán lớn không?** Có: hai list con đã xếp được trộn thành list mới đã xếp.

Nếu điều kiện cơ sở chỉ là `len(items) == 1`, lời gọi với list rỗng sẽ không dừng; chia list rỗng tiếp tục tạo hai list rỗng và đệ quy vô hạn, cuối cùng gây `RecursionError`. Cơ sở `<= 1` xử lý cả rỗng và một phần tử.

## 5. Big-O và so sánh

Merge sort có thời gian **O(n log n)** ở tốt nhất, trung bình và xấu nhất: mỗi tầng chia/trộn xử lý tổng cộng O(n), có O(log n) tầng. Bộ nhớ phụ là **O(n)** cho các list kết quả/trộn; độ sâu ngăn xếp đệ quy là **O(log n)**. Với 50.000 sản phẩm, độ sâu chỉ khoảng 16 tầng và công việc cỡ n log₂n (khoảng 780.000 bước so sánh), nên chạy nhanh. Selection sort cần khoảng n(n−1)/2 phép so sánh, cỡ 1,25 tỷ ở 50.000 phần tử, tức tăng bậc hai và chậm hơn rất nhiều.
