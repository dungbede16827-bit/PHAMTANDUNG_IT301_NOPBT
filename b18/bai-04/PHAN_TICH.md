# Phân tích và thiết kế — Vietjet Boarding CLI

## Dữ liệu và quy tắc

Mỗi khách là `[mã vé, nhóm, ghế]`. Mã vé chuẩn hóa thành chữ hoa dạng `VJ` và bốn chữ số; nhóm được chuẩn hóa thành một trong ba tên chính thức; ghế được chuẩn hóa thành hàng (1–40) và chữ A–F viết hoa. Ghế và mã vé không được trùng trong danh sách chờ.

Khóa xếp là `(độ ưu tiên nhóm tăng, -hàng, chữ ghế tăng)`: Hỗ trợ đặc biệt có hạng 0, SkyBoss hạng 1, Thường hạng 2. Đổi dấu số hàng để hàng lớn có khóa nhỏ hơn, trong khi chữ ghế giữ thứ tự tăng. Ví dụ trong nhóm Thường, `31A` có khóa `(2, -31, 'A')`, nhỏ hơn `(2, -31, 'F')`; `31F` nhỏ hơn ghế `12A` vì `-31 < -12`.

## Input / Output

| Chức năng | Input | Output thường | Lỗi / trường hợp biên |
|---|---|---|---|
| 1. Xem thứ tự | Chọn `1` | In danh sách theo khóa trên, có đánh số | Không có khách: `Không còn khách chờ`. Chỉ xếp bản sao, danh sách check-in giữ nguyên. |
| 2. Check-in | Mã vé, nhóm, ghế | Chuẩn hóa, thêm khách cuối danh sách chờ; in `Đã check-in <mã>` | Mã sai: `Mã vé phải có dạng VJ và 4 chữ số`; mã trùng: `Hành khách đã check-in: <mã>`; nhóm sai: `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`; ghế sai: `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`; ghế trùng bất kể kiểu chữ: `Ghế <ghế> đã có người`. Khi lỗi, không thêm khách. |
| 3. Mời k khách | k | Lấy k khách đầu theo thứ tự lên máy bay, xóa khỏi danh sách chờ và in mã cách nhau bằng dấu phẩy | k bằng 0, lớn hơn số khách, hoặc không phải số nguyên: `Số khách phải từ 1 đến <n>`. Mời hết thì danh sách chờ trống. |
| 4. Thoát | Chọn `4` | In số khách còn chờ và kết thúc | — |

Các kiểu `vj1007`, `thường`, `25d` được chuẩn hóa thành `VJ1007`, `Thường`, `25D`. Mã vé đã check-in và ghế đã có người đều bị từ chối. Ba tiêu chí xếp lần lượt là nhóm, hàng giảm dần, chữ ghế tăng dần.

## Luồng chương trình

1. Tạo danh sách chờ theo thứ tự check-in bằng `make_passengers()`.
2. Lặp in menu và đọc lựa chọn.
3. Với xem, tạo danh sách xếp mới rồi in; với check-in, kiểm tra dữ liệu trước khi thêm; với mời, xếp bản sao, lấy k khách đầu rồi xóa đúng các khách ấy khỏi danh sách gốc.
4. Bắt `ValueError`, in `Lỗi: <thông báo>` và quay lại menu. Dừng khi chọn 4.

## Insertion sort

Ở mỗi lượt, giữ khách tại vị trí hiện tại, so khóa với các khách phía trước và dịch khách có khóa lớn hơn sang phải; chèn khách đang giữ vào chỗ trống đầu tiên. Thuật toán xếp trên bản sao gồm các bản ghi được chép riêng, nên xem thứ tự không làm đổi dữ liệu gốc.

Chạy tay trên sáu khách mẫu, ký hiệu `mã/nhóm/ghế`:

- Ban đầu: `[VJ1001/Thường/12C, VJ1002/SkyBoss/2A, VJ1003/Thường/31F, VJ1004/Hỗ trợ đặc biệt/18B, VJ1005/Thường/31A, VJ1006/SkyBoss/1C]`
- B1, chèn VJ1002: `[VJ1002/SkyBoss/2A, VJ1001/Thường/12C, VJ1003/Thường/31F, VJ1004/Hỗ trợ đặc biệt/18B, VJ1005/Thường/31A, VJ1006/SkyBoss/1C]`
- B2, chèn VJ1003: `[VJ1002/SkyBoss/2A, VJ1003/Thường/31F, VJ1001/Thường/12C, VJ1004/Hỗ trợ đặc biệt/18B, VJ1005/Thường/31A, VJ1006/SkyBoss/1C]`
- B3, chèn VJ1004: `[VJ1004/Hỗ trợ đặc biệt/18B, VJ1002/SkyBoss/2A, VJ1003/Thường/31F, VJ1001/Thường/12C, VJ1005/Thường/31A, VJ1006/SkyBoss/1C]`
- B4, chèn VJ1005: `[VJ1004/Hỗ trợ đặc biệt/18B, VJ1002/SkyBoss/2A, VJ1003/Thường/31F, VJ1005/Thường/31A, VJ1001/Thường/12C, VJ1006/SkyBoss/1C]`
- B5, chèn VJ1006: `[VJ1004/Hỗ trợ đặc biệt/18B, VJ1002/SkyBoss/2A, VJ1006/SkyBoss/1C, VJ1005/Thường/31A, VJ1003/Thường/31F, VJ1001/Thường/12C]`

Lưu đồ:

```text
[Bắt đầu] -> [chép từng khách] -> [i = 1]
                                      |
                                i < n? --không--> [trả bản sao] -> [Kết thúc]
                                      | có
                      [current = khách i; j = i - 1]
                                      |
                   j >= 0 và key[j] > key[current]?
                       | có                     | không
              [dịch j sang phải; j--]      [chèn current tại j+1]
                       |                          |
                       └──── lặp so khóa ─────────┘
                                      |
                                   [i++] -> kiểm tra i < n
```

## Kiểm tra

Đề bài yêu cầu `python kiem_tra.py` đạt 4 mục, nhưng thư mục ban đầu không có `kiem_tra.py` hoặc khung Vietjet; các tệp sẵn có ở đây thuộc bài FUTA cũ. Vì vậy, chưa có bộ kiểm tra chính thức để chạy. Có thể kiểm tra thủ công luồng mẫu bằng cách chạy `python main.py`; kết quả xem ban đầu phải là VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001.
