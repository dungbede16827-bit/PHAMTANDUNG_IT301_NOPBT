# Phân tích và thiết kế — Bách Hóa Xanh Price Board CLI

## Dữ liệu và quy tắc
Mỗi phần tử là [tên, giá]. Tên được bỏ khoảng trắng ở hai đầu và so trùng bằng casefold(); giá là số nguyên trong đoạn 1.000–500.000 đồng/kg. Các thao tác xem tạo bản sao độc lập từng cặp để không làm đổi dữ liệu nhập kho.

## Input / Output

| Chức năng | Input | Output thường | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem bảng giá | Chọn 1 | In mọi mặt hàng tăng theo giá, đồng giá theo tên | Không có lỗi dữ liệu |
| 2. Thêm | Tên, giá dạng chữ | Thêm cuối danh sách nhập; báo Đã thêm <tên> | Tên rỗng: Tên mặt hàng không được để trống; tên trùng bất kể hoa thường: Mặt hàng đã có: <tên>; giá sai: Giá phải là số nguyên từ 1000 đến 500000. Danh sách không đổi khi lỗi. |
| 3. Đổi giá | Tên, giá mới | Cập nhật giá, báo tên chuẩn và giá cũ/mới | Không tìm thấy: Không có mặt hàng <tên>; giá sai như trên. Danh sách giữ nguyên khi lỗi. |
| 4. k rẻ nhất | k dạng chữ | In k dòng đầu của bảng đã xếp | Ngoài 1..n, số thực, chữ hoặc rỗng: Số mặt hàng phải từ 1 đến <n>. |
| 5. Thoát | Chọn 5 | In số mặt hàng hiện có rồi kết thúc | — |

Tên trùng ví dụ hành lá và Hành lá được nhận diện là một mặt hàng; tên in ra khi đổi giá giữ cách viết đã lưu. Giá 999, 500001, 12.5, -2000, chữ và chuỗi rỗng đều bị từ chối. Ba mặt hàng đồng giá được xếp tên tăng dần ổn định theo quy tắc. Bảng gốc giữ thứ tự nhập sau khi xem. Với 2.000 phần tử, Selection sort cần khoảng 2 triệu phép so sánh khóa.

## Luồng chương trình
1. Tạo danh sách ban đầu bằng make_items().
2. In menu, đọc lựa chọn; lặp cho đến lựa chọn 5.
3. Gọi hàm nghiệp vụ tương ứng; bắt ValueError và in Lỗi: <thông báo>.
4. Xem bảng dùng bản sao; thêm nối cuối; đổi giá sửa đúng phần tử tìm được; xem k lấy tiền tố của bảng đã xếp.

## Selection sort
Bản sao được tạo bằng cách chép từng cặp [tên, giá]. Với mỗi vị trí i, tìm phần tử nhỏ nhất trong đoạn i..n-1 theo khóa (giá, tên.casefold()), rồi đổi chỗ với phần tử ở i.

Chạy tay trên mẫu (dạng 	ên:giá):

- Ban đầu: [Cải ngọt:18000, Cà chua:25000, Hành lá:8000, Khoai tây:32000, Cà rốt:22000]
- B1: [Hành lá:8000, Cà chua:25000, Cải ngọt:18000, Khoai tây:32000, Cà rốt:22000]
- B2: [Hành lá:8000, Cải ngọt:18000, Cà chua:25000, Khoai tây:32000, Cà rốt:22000]
- B3: [Hành lá:8000, Cải ngọt:18000, Cà rốt:22000, Khoai tây:32000, Cà chua:25000]
- B4: [Hành lá:8000, Cải ngọt:18000, Cà rốt:22000, Cà chua:25000, Khoai tây:32000]

Lưu đồ dạng chữ:

`	ext
[Bắt đầu] -> [chép từng cặp] -> [i = 0]
                                |
                         i < n - 1? --không--> [trả bản sao] -> [Kết thúc]
                                | có
                       [min = i; j = i + 1]
                                |
                           j < n? --không--> [đổi rows[i], rows[min]] -> [i = i + 1] --┐
                                | có                                                        |
                    [so khóa rows[j] và rows[min]]                                        |
                                |                                                         |
                    [min cập nhật nếu cần; j tăng] ---------------------------------------┘
`

Số so sánh khóa luôn (n-1)+(n-2)+...+1 = n(n-1)/2, không phụ thuộc dữ liệu đã gần có thứ tự vì mỗi lượt vẫn quét toàn bộ phần đuôi để xác định nhỏ nhất. Với n=2.000 là 1.999.000. Chỉ chép list ngoài sẽ vẫn dùng chung các list con; đổi items[i][1] sau đó cũng đổi giá trong bảng đã lấy.
