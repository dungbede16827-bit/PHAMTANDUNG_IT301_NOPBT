# Phân tích và thiết kế: An Khang Prescription CLI

## 1. Input / Output

| Chức năng | Input | Trường hợp thường | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Tạo đơn | Điện thoại (10 chữ số, có thể có khoảng trắng); chuỗi dòng thuốc phân cách bằng dấu phẩy | Chuẩn hóa điện thoại, mã thuốc thành chữ hoa; thêm đơn và trả mã `DTxxxx`. Ví dụ `PARA x2, VITC x1`. | Điện thoại sai → `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Dòng thiếu `x`, mã ngoài 2–8 chữ/số, lượng ngoài 1–10, ký tự lạ hoặc dòng rỗng → `Dòng thuốc sai dạng: <phần sai>`. Mã thuốc trùng không phân biệt hoa thường → `Thuốc lặp trong đơn: <MÃ>`. Mọi lỗi không làm tăng bộ đếm mã. |
| 2. Tra cứu theo khách | Điện thoại và lựa chọn menu phụ `1` hoặc `2` | `1`: in mã đơn theo thứ tự tạo. `2`: cộng số lượng từng thuốc qua các đơn, in thuốc có tổng cao nhất; hòa thì chọn thuốc được thêm vào tổng trước. | Sai điện thoại → lỗi định dạng. Không có đơn hoặc đã hủy hết → `Khách <số> chưa có đơn`. Lựa chọn phụ khác `1`/`2` → `Lựa chọn không hợp lệ.` |
| 3. Hủy đơn | Mã đơn (không phân biệt hoa thường, bỏ khoảng trắng đầu/cuối) | Xóa đơn khỏi `orders` và mã khỏi danh sách của khách trong `by_phone`; in số khách. | Mã không tồn tại/đã hủy → `Không có đơn <MÃ>`. Khi hủy đơn cuối của khách, xóa khóa khách khỏi `by_phone`. |
| 4. Thoát | Lựa chọn `4` | In số đơn còn lưu và kết thúc. | Lựa chọn ngoài `1`–`4` → thông báo lựa chọn không hợp lệ và hiện lại menu. |

## 2. Luồng chương trình

1. Khởi tạo sổ mẫu gồm `orders` (mã đơn → thông tin đơn), `by_phone` (điện thoại → list mã đơn) và `next` (số mã tiếp theo).
2. In menu chính, đọc lựa chọn; `4` thì in số đơn và thoát.
3. Tạo đơn: kiểm tra điện thoại, phân tích toàn bộ dòng thuốc, kiểm tra lặp; chỉ sau khi tất cả hợp lệ mới lấy `next`, tạo mã và cập nhật cả hai dict.
4. Tra cứu khách: đọc điện thoại và lựa chọn phụ; danh sách đơn đọc trực tiếp từ `by_phone`; thuốc mua nhiều nhất chỉ tổng hợp các đơn trong danh sách đó.
5. Hủy đơn: tìm và xóa khỏi `orders`, đồng thời xóa mã khỏi list khách; nếu list rỗng thì xóa khóa khách.
6. Lỗi nghiệp vụ được in thành `Lỗi: <nội dung>` và chương trình tiếp tục. Lựa chọn sai cũng quay lại menu.

```text
book = make_book()
lặp:
    in menu; choice = đọc lựa chọn
    nếu choice == 4: in số đơn; dừng
    thử:
        nếu tạo: kiểm tra phone và parse_items trước; sau đó mới cấp mã và lưu
        nếu tra: lấy list mã theo phone; liệt kê hoặc tính thuốc mua nhiều nhất
        nếu hủy: xóa đơn và cập nhật index theo khách
    nếu ValueError: in "Lỗi: " + nội dung
```

## 3. Hai dict sau từng thao tác của kịch bản màn hình

Ký hiệu mỗi đơn là `mã: (điện thoại, [(thuốc, lượng), ...])`. `by_phone` giữ mã đơn theo thứ tự tạo. Tra cứu không thay đổi dữ liệu. Các hàng bên dưới lần lượt phản ánh thao tác tạo/tra/hủy trong kịch bản kiểm tra mẫu.

| Sau thao tác | `orders` | `by_phone` |
|---|---|---|
| Khởi tạo | `DT0001:(0912345678,[PARA×2,VITC×1])`; `DT0002:(0987654321,[AMOX×1])`; `DT0003:(0912345678,[VITC×3])` | `0912345678:[DT0001,DT0003]`; `0987654321:[DT0002]` |
| Tra danh sách / thuốc nhiều nhất của 0912345678 | Không đổi | Không đổi |
| Tạo đơn có thuốc lặp (bị từ chối) | Không đổi; chưa cấp DT0004 | Không đổi |
| Tạo đơn sai dạng `AMOX 2` (bị từ chối) | Không đổi; vẫn chưa cấp DT0004 | Không đổi |
| Tạo `AMOX x2` cho 0987654321 | Thêm `DT0004:(0987654321,[AMOX×2])` | `0912345678:[DT0001,DT0003]`; `0987654321:[DT0002,DT0004]` |
| Tra khách 0900000000 (không có đơn) | Không đổi | Không đổi |
| Tra danh sách 0912345678 | Không đổi | Không đổi |
| Hủy DT0001 | Xóa DT0001; còn DT0002, DT0003, DT0004 | `0912345678:[DT0003]`; `0987654321:[DT0002,DT0004]` |
| Hủy DT0009 (không tồn tại) | Không đổi | Không đổi |
| Tra danh sách 0912345678 | Không đổi | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

Phải kiểm tra điện thoại và phân tích toàn bộ dòng thuốc trước khi tăng `next` hoặc ghi vào dict. Nếu lấy mã trước, đơn lỗi sẽ làm bộ đếm nhảy và tạo khoảng trống (ví dụ lỗi đầu tiên khiến đơn hợp lệ kế tiếp thành `DT0005` thay vì `DT0004`). Cập nhật chỉ diễn ra sau khi dữ liệu hợp lệ.

Với `n` đơn toàn chuỗi và `k` đơn của khách đang tra, tìm list mã qua dict `by_phone` trung bình `O(1)`, rồi lấy danh sách là `O(k)` để trả kết quả. Duyệt list toàn bộ đơn cũ là `O(n)` cho mỗi tra cứu. Với 30.000 đơn và 3.000 khách, dict tránh khoảng 90 triệu lần kiểm tra đơn; công việc tra danh sách tương ứng với tổng số đơn của khách được trả về.
