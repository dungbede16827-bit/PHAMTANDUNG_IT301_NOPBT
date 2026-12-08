# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy và thông báo |
|---|---|---|---|
| Xem lộ trình | Không | Các điểm theo thứ tự, dạng `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng hiển thị dòng rỗng |
| Chèn điểm | Vị trí 1..n+1, tên 1..40 ký tự sau bỏ khoảng trắng | Chèn tại chỗ; `Đã chèn vào vị trí i (dịch k điểm).` | Vị trí sai: `Lỗi: Vị trí phải từ 1 đến <n+1>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; tên trống/quá dài: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| Xóa điểm | Vị trí 1..n | Xóa tại chỗ; `Đã xóa <tên> (dịch k điểm).` | Lộ trình rỗng hoặc vị trí sai: `Lỗi: Vị trí phải từ 1 đến <n>` (rỗng cho giới hạn 0); không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| Sắp lại | Menu phụ 1 đảo toàn bộ; 2 nhập k trong 1..n | Thông báo số lần đổi chỗ; xoay giữ thứ tự tương đối | Menu phụ sai: `Lựa chọn không hợp lệ.`; k sai: `Lỗi: Vị trí phải từ 1 đến <n>`; k không phải số nguyên báo lỗi vị trí |
| Thoát | Menu chính 5 | `Chúc tài xế giao hàng thuận lợi!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

`insert_stop`, `remove_stop`, `reverse_range`, `reverse_route`, `rotate_route` chỉ thao tác trên list nhận vào và trả số lần dịch/đổi chỗ cần báo. Các hàm nghiệp vụ không đọc hoặc in dữ liệu.

## 2. Luồng chương trình

```text
tạo bản sao lộ trình mẫu
lặp:
    in menu chính, đọc lựa chọn
    1: in danh sách điểm có đánh số
    2: đọc vị trí và tên; gọi insert_stop; in số điểm dịch hoặc lỗi
    3: đọc vị trí; gọi remove_stop; in tên đã xóa và số điểm dịch hoặc lỗi
    4: in menu phụ
       1: gọi reverse_route, in số lần đổi chỗ
       2: đọc k; gọi rotate_route, in số lần đổi chỗ hoặc lỗi
       khác: in lỗi menu phụ
    5: in lời chúc và dừng
    khác: in lỗi menu chính rồi lặp tiếp
```

## 3. Số điểm phải dịch khi chèn và xóa

Với lộ trình ban đầu có n điểm, chèn ở vị trí 1-based p cần dịch các điểm từ p đến n sang phải: `n - p + 1`. Xóa ở vị trí p cần dịch các điểm phía sau sang trái: `n - p`.

| Thao tác | Vị trí 1 | Vị trí giữa p | Vị trí cuối |
|---|---:|---:|---:|
| Chèn (kết quả có n+1 điểm) | n điểm | n − p + 1 điểm | 0 điểm (p=n+1) |
| Xóa (lộ trình có n điểm) | n − 1 điểm | n − p điểm | 0 điểm |

Chèn và xóa có thời gian O(n) trong trường hợp xấu nhất vì phải dịch phần tử; bộ nhớ phụ O(1). Trường hợp chèn cuối hoặc xóa cuối chỉ mất O(1) thao tác dịch.

## 4. Xoay bằng ba lần đảo

Với 5 điểm mẫu và k=3, cần đưa ba điểm đầu xuống cuối nhưng vẫn giữ nguyên thứ tự. Chia thành phần đầu `[Kho Quận 1, Chợ Bến Thành]` và phần sau `[Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`.

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn đầu (chỉ số 0..1) | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau (chỉ số 2..4) | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list (chỉ số 0..4) | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

Đảo từng phần làm ngược thứ tự nội bộ của cả hai nhóm. Đảo toàn bộ lần cuối vừa đảo thứ tự hai nhóm, vừa đảo nội bộ mỗi nhóm lần nữa; vì vậy mỗi nhóm trở lại thứ tự ban đầu và nhóm sau đứng trước nhóm đầu.

Đảo đoạn có độ dài m đổi chỗ `floor(m/2)` lần. Với k trong 1..n, số lần đổi chỗ của xoay là `floor((k−1)/2) + floor((n−k+1)/2) + floor(n/2)`, thời gian O(n), bộ nhớ phụ O(1). Hàm dùng ba lần đảo bằng hai chỉ số và không tạo list mới. Cách cắt lát thường cần list phụ O(n) ngoài list kết quả.
