# Phân tích và thiết kế: Viettel Post Manifest CLI

## 1. Input / Output

| Chức năng | Input | Kết quả thường | Bẫy và lỗi |
|---|---|---|---|
| Xem các bưu cục | Không | In số bưu phẩm từng bưu cục theo thứ tự danh sách | Bưu cục rỗng in số 0 |
| Nhận bưu phẩm | Số bưu cục, mã, giờ | Thêm cuối bưu cục, in `Đã nhận <mã> tại bưu cục <tên>` | Kiểm tra lần lượt: số bưu cục `Bưu cục phải từ 1 đến <k>`; mã `Mã bưu phẩm phải có dạng VP và 4 chữ số`; mã trùng toàn hệ thống `Mã bưu phẩm đã có: <mã>`; giờ sai `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; giờ lùi `Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)`. Lỗi không thay đổi dữ liệu |
| Xem bảng kê chung | Không | In các dòng theo giờ và `Tổng <n> bưu phẩm, <c> phép so sánh` | Cùng giờ, bưu cục đứng trước được ưu tiên; không bưu cục/mọi bưu cục rỗng trả list mới rỗng, 0 so sánh; một bưu cục trả bản sao; nguồn không bị sửa |
| Xem trong khung giờ | Giờ bắt đầu, kết thúc | In các bưu phẩm có `start <= giờ <= end` | Giờ không hợp lệ dùng thông báo định dạng giờ; start muộn hơn end: `Giờ bắt đầu không được muộn hơn giờ kết thúc`; không có kết quả: `Không có bưu phẩm trong khung giờ này` |
| Thoát | Chọn 5 | In `Tạm biệt!` và dừng | Lựa chọn ngoài 1–5 báo lựa chọn không hợp lệ rồi tiếp tục |

Mã được trim và chuyển chữ hoa trước khi lưu. Mã phải có dạng `VP` cùng đúng bốn chữ số và không trùng, không phân biệt hoa thường. Các hàm nghiệp vụ không gọi `input()` hoặc `print()`; lỗi dữ liệu được ném bằng `ValueError`.

## 2. Luồng chương trình

1. Tạo dữ liệu bằng `make_offices()`.
2. In menu, đọc lựa chọn và lặp đến khi chọn 5.
3. Chức năng 1 duyệt các bưu cục và in tên, số lượng.
4. Chức năng 2 đọc số bưu cục, mã, giờ; `add_parcel` kiểm tra theo đúng thứ tự yêu cầu, rồi mới thêm vào cuối.
5. Chức năng 3 gọi `merge_all`, in các dòng và tổng số phần tử/phép so sánh.
6. Chức năng 4 kiểm tra khung giờ, trộn chung, lọc hai đầu bao gồm.
7. Bất cứ `ValueError` nào được in với tiền tố `Lỗi:`; menu tiếp tục. Lựa chọn ngoài phạm vi cũng tiếp tục.

```text
offices = make_offices()
lặp menu:
  đọc choice
  nếu 1: in tên và số lượng từng bưu cục
  nếu 2: đọc office, code, time; thêm; in xác nhận
  nếu 3: rows, count = merge_all; in rows và tổng
  nếu 4: đọc start, end; lọc; in rows hoặc câu không có
  nếu 5: in lời chào; dừng
  nếu ValueError: in "Lỗi: " + nội dung
```

## 3. `merge_all`: các bước, lưu đồ và chạy tay

`merge_two(left, right)` dùng hai chỉ số đầu đọc. Khi cả hai phía còn phần tử, tăng bộ đếm đúng một lần, so giờ và đưa phần tử sớm hơn vào list mới. Khi một phía hết, nối phần đuôi còn lại; các phần tử được nối không cần so sánh. Hàm không sửa hai list đầu vào.

`merge_all(offices)` khởi tạo `result = []`, `total = 0`; lần lượt với từng bưu cục gọi `merge_two(result, parcels)`, thay result bằng list mới và cộng số so sánh. Vì vậy thứ tự ưu tiên nguồn được giữ qua mỗi lần trộn.

Lưu đồ dạng chữ:

```text
 [result rỗng, count 0]
           |
 [Còn bưu cục tiếp theo?] -- không --> [Trả result, count]
           | có
 [merge_two(result, parcels)]
           |
 [result = list mới; cộng comparisons]
           |
       quay lại kiểm tra
```

Chạy tay với dữ liệu mẫu:

| Sau bưu cục | Kết quả theo `(giờ, mã)` | So sánh lần này | Tổng |
|---|---|---:|---:|
| Khởi đầu | `[]` | 0 | 0 |
| Cầu Giấy | `07:10 VP1001, 08:40 VP1004, 10:05 VP1007` | 0 | 0 |
| Hà Đông | `07:10 VP1001, 07:10 VP1002, 08:40 VP1004, 09:00 VP1005, 10:05 VP1007` | 4 | 4 |
| Long Biên | `06:55 VP1003, 07:10 VP1001, 07:10 VP1002, 08:40 VP1004, 08:40 VP1006, 09:00 VP1005, 10:05 VP1007, 11:30 VP1008` | 7 | 11 |

## 4. Vì sao cùng giờ đúng thứ tự

Trong `merge_two`, điều kiện `left_time <= right_time` lấy phần tử bên trái khi giờ bằng nhau. Trước lần trộn thứ i, `result` đã chứa các bưu cục 1..i−1 theo ưu tiên; `parcels` là bưu cục i. Khi giờ bằng nhau, left được lấy trước, nên các bưu cục cũ đứng trước bưu cục mới. Trong mỗi list đầu vào, thứ tự cùng giờ sẵn có cũng được giữ bởi phép trộn ổn định. Ví dụ `VP1001` thuộc Cầu Giấy được ghi trước `VP1002` thuộc Hà Đông dù mã không được dùng làm tiêu chí.

## 5. Chi phí khi có k bưu cục

Giả sử mỗi bưu cục có m bưu phẩm. Lần trộn thứ i xử lý khoảng `i*m` phần tử; tổng số phần tử được chép qua các lần trộn là `m(1 + 2 + ... + k) = m*k*(k+1)/2`, xấp xỉ `k²*m/2`. Tổng thời gian tối đa theo kích thước là O(k²m), bộ nhớ list kết quả tạm thời O(km). Với 20 bưu cục và 2.000 bưu phẩm mỗi bưu cục, thuật toán vẫn chỉ chép cỡ 420.000 phần tử, phù hợp giới hạn kiểm tra.

Một hướng ít tốn hơn là ghép cặp các list theo từng vòng (trộn cân bằng kiểu cây), để mỗi bưu phẩm chỉ đi qua khoảng `log₂(k)` tầng; độ phức tạp gần O(km log k). Cách đó cần quy tắc ưu tiên chỉ số bưu cục gốc để bảo toàn thứ tự khi giờ bằng nhau.
