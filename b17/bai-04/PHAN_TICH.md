# Phân tích lỗi: báo cáo số phép so sánh

Phép so sánh được tính là một lần đối chiếu hai giá trị dữ liệu trong list. Bộ đếm tăng ngay trước phép đối chiếu và vẫn tăng khi kết quả không làm thay đổi list.

## 1. Mỗi dòng `dem += 1` ban đầu đang đếm gì

| Hàm | Vị trí bộ đếm ban đầu | Thực ra đếm |
|---|---|---|
| Selection | Sau vòng lặp tìm `min_index` | Số lượt của vòng ngoài, tương ứng số lần đổi chỗ (kể cả tự đổi chỗ), không phải phép so sánh phần tử. |
| Bubble | Bên trong `if a[j] > a[j + 1]` | Số lần đổi chỗ; các phép so sánh không cần đổi chỗ bị bỏ qua. |
| Insertion | Bên trong thân `while` | Số lần dịch phần tử; lần so sánh làm điều kiện sai để dừng vòng bị bỏ qua. |

## 2. Selection trên list đã xếp

Với 5 phần tử, các lượt của vòng ngoài lần lượt có 4, 3, 2, 1 lần so sánh ở vòng trong. Tổng là `4 + 3 + 2 + 1 = 10`. List đã xếp vẫn phải được quét hết để tìm phần tử nhỏ nhất ở mỗi lượt. Bộ đếm cũ đặt sau vòng trong nên chỉ báo 4 lượt ngoài.

## 3. Bubble trên list gần xếp xong

Đầu vào `[12, 25, 18, 31, 40]`:

| Lượt | Các cặp được so sánh | Đổi chỗ |
|---|---|---|
| 1 | (12,25), (25,18), (25,31), (31,40) | (25,18) |
| 2 | (12,18), (18,25), (25,31) | Không |

Tổng thực tế là 7 phép so sánh. Bộ đếm ban đầu chỉ nằm trong nhánh đổi chỗ nên báo 1.

## 4. Insertion trên list gần xếp xong

Với cùng đầu vào:

| Lượt chèn | So sánh phần tử với `key` | Lý do dừng vòng dịch |
|---|---|---|
| `key = 25` | `12 > 25` (sai) | Điều kiện so sánh sai |
| `key = 18` | `25 > 18` (đúng), `12 > 18` (sai) | Điều kiện so sánh sai |
| `key = 31` | `25 > 31` (sai) | Điều kiện so sánh sai |
| `key = 40` | `31 > 40` (sai) | Điều kiện so sánh sai |

Có 5 phép so sánh dữ liệu. Bộ đếm ban đầu chỉ tăng khi điều kiện đúng và có dịch phần tử, nên báo 1. Bản sửa tách `j >= 0` ra khỏi phép so sánh dữ liệu, tăng bộ đếm trước `a[j] <= key`, nhờ đó đếm cả lần đối chiếu làm vòng dừng.

## 5. Vì sao dòng xếp ngược trùng số đúng

Ở list xếp ngược, mọi phép so sánh của Bubble đều dẫn tới đổi chỗ; mọi phép so sánh của Insertion đều dẫn tới dịch phần tử. Vì vậy bộ đếm cũ tình cờ đếm đủ mọi phép so sánh dữ liệu. Trường hợp này không phát hiện được việc bỏ sót các so sánh không làm thay đổi list.

## 6. Bảng sau khi sửa và thuật toán nên dùng

| Dữ liệu | Selection | Bubble | Insertion | Gợi ý theo số phép so sánh |
|---|---:|---:|---:|---|
| Đã xếp | 10 | 4 | 4 | Bubble hoặc Insertion |
| Gần xếp xong | 10 | 7 | 5 | Insertion |
| Xáo trộn | 10 | 9 | 8 | Insertion trong bốn trường hợp này |
| Xếp ngược | 10 | 10 | 10 | Hòa theo số phép so sánh; với dữ liệu lớn nên cân nhắc thuật toán `O(n log n)` |

Với bộ dữ liệu 5 phần tử của bài, Insertion có số so sánh thấp nhất ở dữ liệu gần xếp xong và xáo trộn; khi đã xếp thì hòa với Bubble. Đây chỉ là kết luận theo số phép so sánh của các ví dụ này, không phải kết luận rằng một thuật toán luôn nhanh nhất.

## 7. Đếm thêm `j >= 0`

Nếu tính cả phép kiểm tra điều kiện chỉ số `j >= 0`, cần tăng bộ đếm cho mỗi lần kiểm tra điều kiện đó, kể cả lần sai làm thoát vòng. Đây là loại phép kiểm tra khác với so sánh hai phần tử dữ liệu. Khi `n` tăng gấp đôi, số so sánh dữ liệu ở trường hợp xấu nhất vẫn tăng xấp xỉ gấp bốn lần (`n(n-1)/2`); số kiểm tra điều kiện chỉ số cũng có bậc tăng trưởng bậc hai, nên kết luận tăng xấp xỉ bốn lần không đổi.

## 8. Bộ dữ liệu thử

| Dữ liệu | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| List rỗng | 0 | 0 | 0 |
| Một phần tử | 0 | 0 | 0 |
| 100 phần tử đã xếp | 4950 | 99 | 99 |
| 100 phần tử xếp ngược | 4950 | 4950 | 4950 |
