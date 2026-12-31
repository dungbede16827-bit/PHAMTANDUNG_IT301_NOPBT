# Phân tích và thiết kế Fahasa Gift Voucher CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem sách | Không có; dùng kho hiện tại | Mỗi sách in `stt. mã | tên | giá`, sau cùng `Có n cuốn` | Kho rỗng vẫn in `Có 0 cuốn` |
| 2. Tìm một phiếu | Một số tiền nguyên 1.000–5.000.000, có thể có dấu chấm phân cách | In cặp hai sách khác nhau theo thứ tự kho, hoặc câu không có cặp | Chữ, rỗng, ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000`; phiếu 240.000 ban đầu không ghép được; kho rỗng trả `None` |
| 3. Tìm nhiều phiếu | Các số tiền ngăn bằng `;`; mục rỗng được bỏ qua | Một kết quả cho mỗi phiếu hợp lệ, đúng thứ tự nhập | Không có mục nào: `Lỗi: Chưa nhập phiếu nào`; phiếu sai: `Lỗi: Phiếu thứ k: Số tiền phải là số nguyên từ 1000 đến 5000000`; lỗi xảy ra trước khi in kết quả nào |
| 4. Thêm sách | Mã FH và 3 chữ số, tên 1–40 ký tự, giá hợp lệ | Thêm vào cuối kho, cập nhật tập mã và in `Đã thêm mã | tên | giá` | Mã sai, mã trùng, tên sai hoặc giá sai báo đúng thông báo tương ứng; kho không đổi |
| 5. Thoát | Chọn `5` | `Kho có n cuốn. Tạm biệt!` | — |

Tiền được đọc thành số nguyên nội bộ, rồi định dạng dấu chấm và `đ` khi in. Chọn menu ngoài `1`–`5` báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu.

## 2. Luồng chương trình

1. Tạo kho theo thứ tự `make_books()` và tập mã hiện có.
2. In menu, đọc lựa chọn. Với lựa chọn 1, in kho; lựa chọn 2, kiểm tra tiền rồi tìm một cặp; lựa chọn 3, kiểm tra toàn bộ phiếu rồi tìm từng phiếu; lựa chọn 4, xác thực dữ liệu rồi mới cập nhật kho; lựa chọn 5, in số sách và kết thúc.
3. Mỗi lỗi dữ liệu được bắt trong thao tác hiện tại, in `Lỗi: ...`, rồi vòng lặp tiếp tục.

### Mã giả `find_pair(books, voucher)`

```text
từ_điển giá_đến_cuốn = rỗng
với từng cuốn hiện tại theo thứ tự kho:
    giá_cần_tìm = voucher - giá_cuốn_hiện_tại
    nếu giá_cần_tìm có trong từ_điển:
        trả về (cuốn đã lưu, cuốn hiện tại)
    nếu giá hiện tại chưa có trong từ_điển:
        lưu cuốn hiện tại theo giá
trả về None
```

## 3. Các bước `find_pair`, lưu đồ và chạy tay

- **B1:** Tạo từ điển rỗng, khóa là giá, giá trị là cuốn đầu tiên gặp ở mức giá đó.
- **B2:** Duyệt từng cuốn theo thứ tự nhập kho.
- **B3:** Tính `giá cần tìm = giá phiếu - giá cuốn hiện tại`.
- **B4:** Tra giá cần tìm trong từ điển. Nếu có, trả cuốn đã gặp trước và cuốn hiện tại.
- **B5:** Nếu chưa có, ghi cuốn hiện tại nếu đây là lần đầu gặp mức giá.
- **B6:** Hết kho mà chưa tìm thấy thì trả `None`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo từ điển rỗng]
    B --> C{Còn cuốn?}
    C -- Không --> D[Trả None]
    C -- Có --> E[Lấy cuốn hiện tại, tính giá cần tìm]
    E --> F{Giá cần tìm đã có?}
    F -- Có --> G[Trả cuốn đã lưu và cuốn hiện tại]
    F -- Không --> H{Giá hiện tại đã lưu?}
    H -- Không --> I[Lưu cuốn hiện tại theo giá]
    H -- Có --> C
    I --> C
```

Chạy tay với phiếu 200.000đ (bảng ghi bước đến khi tìm thấy; từ điển viết dạng `giá: mã`):

| Cuốn đang xét | Giá cần tìm | Đã có trong từ điển? | Từ điển sau bước đó |
|---|---:|---|---|
| FH101, 65.000đ | 135.000đ | Chưa | `{65.000: FH101}` |
| FH102, 120.000đ | 80.000đ | Chưa | `{65.000: FH101, 120.000: FH102}` |
| FH103, 85.000đ | 115.000đ | Chưa | `{65.000: FH101, 120.000: FH102, 85.000: FH103}` |
| FH104, 135.000đ | 65.000đ | Có (FH101) | Dừng, trả `(FH101, FH104)` |

## 4. Tra trước rồi mới ghi; hai cuốn cùng giá

Nếu ghi cuốn hiện tại trước khi tra, cuốn FH102 giá 120.000đ sẽ tự đưa giá 120.000đ vào từ điển; khi xét FH102, giá cần tìm cũng là 120.000đ với phiếu 240.000đ. Thuật toán có thể trả FH102 ghép với chính nó dù kho lúc này chỉ có một cuốn giá đó.

Chạy theo thứ tự ngược (ghi rồi tra) trên kho ban đầu với phiếu 240.000đ: FH108 giá 115.000đ ghi `115.000`; FH107 ghi `45.000`; FH106 ghi `50.000`; FH105 ghi `85.000`; FH104 ghi `135.000`; **FH102 giá 120.000đ được ghi, rồi tra giá cần tìm 120.000đ và thấy chính FH102**. Tra trước rồi ghi đảm bảo từ điển chỉ chứa cuốn đứng trước, nên không thể ghép một cuốn với chính nó.

Hai cuốn khác nhau cùng giá vẫn hợp lệ: khi xét FH105 giá 85.000đ trong phiếu 170.000đ, thuật toán tra trước và chưa có 85.000đ; sau đó ghi FH105. Đến FH103 (giá cũng 85.000đ), cần tìm 85.000đ và thấy FH105, do đó trả cặp FH105/FH103 theo thứ tự duyệt. Với quy tắc dừng ở cặp đầu tiên, dữ liệu kho thực tế xét FH103 trước FH105 nên kết quả là FH103 + FH105.

## 5. Số cặp và Big-O

Vét cạn xét từng cặp khác vị trí: `n(n-1)/2` cặp. Với 8 cuốn là `8×7/2 = 28` cặp; với 200.000 cuốn là `200.000×199.999/2 = 19.999.900.000` cặp.

| Cách làm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| Vét cạn | O(n²) | O(1) |
| Bảng băm duyệt một lượt | O(n) trung bình | O(n) |

`find_pair` không sắp xếp hay sửa list sách. Từ điển giữ tối đa một mục cho mỗi mức giá đã gặp.
