# Phân tích và thiết kế Ahamove Batch Import CLI

## 1. Input / Output

| Chức năng | Input | Kết quả thường | Bẫy / lỗi |
|---|---|---|---|
| 1. Xem mã đã nhập | Không có | In từng mã theo vị trí, cuối cùng `Có n mã` | Kho rỗng vẫn in `Có 0 mã` |
| 2. Kiểm tra lô | Mã phân cách bằng dấu phẩy | `Lô n mã: không có mã lặp` hoặc vị trí lần lặp đầu tiên và mã tương ứng | Chuẩn hóa chữ thường/khoảng trắng trước khi so. Lô rỗng báo `Lỗi: Lô không có mã nào`; mã sai báo `Lỗi: Mã đơn không hợp lệ: <chuỗi đã nhập>`; không thay đổi kho |
| 3. Nhập lô | Một lô mã phân cách bằng dấu phẩy | Thêm mã chưa có, in số thêm và số bỏ; nếu có mã bỏ thì liệt kê theo thứ tự gặp | Trùng trong lô và mã đã có đều bị bỏ. Lô rỗng hoặc chỉ cần một mã sai thì báo lỗi và không nhập mã nào |
| 4. Tra một mã | Một mã đơn | In `Mã <mã> ở vị trí n` hoặc `Chưa có mã <mã>` | Chuẩn hóa trước khi tra; mã sai báo lỗi |
| 5. Thoát | Chọn `5` | `Hệ thống có n mã. Tạm biệt!` | — |

`normalize` bỏ khoảng trắng ở hai đầu và đổi chữ hoa, sau đó kiểm tra mẫu `AH` cùng sáu chữ số. Trong lô, các mục trống giữa dấu phẩy được bỏ qua; nếu không còn mã nào thì báo lô rỗng.

## 2. Luồng chương trình

1. Tạo `stock` từ dữ liệu mẫu, `known` từ các mã trong kho và `positions` ánh xạ mã tới vị trí bắt đầu từ 1.
2. Đọc lựa chọn menu. Xem kho đọc list; kiểm tra lô phân tích/chuẩn hóa toàn bộ rồi tìm lần lặp; nhập lô cũng phân tích toàn bộ trước khi cập nhật; tra mã chuẩn hóa rồi tra dictionary; thoát in số mã.
3. Lỗi dữ liệu được in sau `Lỗi:` và quay lại menu. Một lô chứa mã sai không làm thay đổi kho.

### Mã giả kiểm tra lô

```text
tách theo dấu phẩy, bỏ mục rỗng, chuẩn hóa từng mã
nếu danh sách rỗng: báo lỗi
seen = từ điển mã -> vị trí lần đầu
với từng mã ở vị trí từ 1:
    nếu mã có trong seen: trả (seen[mã], vị trí hiện tại)
    nếu chưa có: seen[mã] = vị trí hiện tại
trả None
```

## 3. Các bước `first_duplicate`, lưu đồ và chạy tay

- **B1:** Tạo từ điển `first_positions` rỗng.
- **B2:** Duyệt mã theo thứ tự, vị trí bắt đầu từ 1.
- **B3:** Tra mã trong từ điển. Nếu đã có, trả vị trí lưu lần đầu và vị trí hiện tại ngay lập tức.
- **B4:** Nếu chưa có, lưu vị trí hiện tại làm lần xuất hiện đầu.
- **B5:** Hết lô mà chưa trùng thì trả `None`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo từ điển rỗng]
    B --> C{Còn mã?}
    C -- Không --> D[Trả None]
    C -- Có --> E[Lấy mã và vị trí hiện tại]
    E --> F{Mã đã có trong từ điển?}
    F -- Có --> G[Trả vị trí đầu và vị trí hiện tại]
    F -- Không --> H[Lưu mã cùng vị trí hiện tại]
    H --> C
```

Chạy tay với `AH000201, AH000202, AH000203, AH000202, AH000201`:

| Vị trí | Mã | Đã gặp chưa? | Từ điển sau bước |
|---:|---|---|---|
| 1 | AH000201 | Chưa | `{AH000201: 1}` |
| 2 | AH000202 | Chưa | `{AH000201: 1, AH000202: 2}` |
| 3 | AH000203 | Chưa | `{AH000201: 1, AH000202: 2, AH000203: 3}` |
| 4 | AH000202 | Có, vị trí 2 | Dừng, trả `(2, 4)` |

Không xét tiếp vị trí 5 vì lần lặp đầu tiên đã được xác định ở vị trí 4.

## 4. Vì sao giữ ba cấu trúc song song

| Cấu trúc | Câu hỏi nó trả lời | Cập nhật khi nào |
|---|---|---|
| `stock` (list) | Mã nào đã nhập, theo thứ tự nào; cần in danh sách | Thêm mã mới vào cuối sau khi lô đã được xác thực |
| `known` (set) | Mã này đã có trong hệ thống hoặc đã thêm trong lô hiện tại chưa? | Khởi tạo từ `stock`; thêm ngay khi chèn mã mới để chặn mã lặp về sau trong cùng lô |
| `positions` (dict) | Mã này ở vị trí nào? | Khởi tạo bằng cách đánh số `stock`; thêm mã mới với vị trí cuối mới sau khi nhập |

List phục vụ thứ tự và hiển thị. Set cho phép kiểm tra trùng trung bình O(1), không phải dò list. Dictionary cho phép tra vị trí trung bình O(1), không cần tìm tuyến tính. Ba cấu trúc phải được đồng bộ khi khởi tạo và mỗi khi thêm mã mới; mã bị bỏ không cập nhật cấu trúc nào.

## 5. Số phép so và Big-O

Bản cũ so mỗi mã với tất cả mã đứng trước. Với 200.000 mã không lặp, số phép so là `0 + 1 + ... + 199.999 = 200.000 × 199.999 / 2 = 19.999.900.000`.

| Thao tác | Cách cũ dùng list | Cách mới dùng bảng băm |
|---|---:|---:|
| Kiểm tra lô n mã | O(n²) | O(n) trung bình, O(n) bộ nhớ phụ |
| Nhập lô n mã | O(n²) khi dò kho và các mã trước | O(n) trung bình, O(n) bộ nhớ phụ đã có cho set |
| Tra một mã | O(n) | O(1) trung bình |

Trong nhập lô, mỗi mã chỉ tra `known` một lần; mã mới được thêm ngay vào `known`, nên lần lặp tiếp theo trong cùng lô được nhận ra. `positions` được cập nhật chỉ cho phần đuôi mới của `stock`.
