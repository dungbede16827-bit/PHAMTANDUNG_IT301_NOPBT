# Phân tích lỗi: báo cáo số đơn theo khung giờ

## 1. List gộp của mã hiện tại

Mã cũ trả về:

```text
['07:05', '07:40', '08:00', '09:15', '10:00', '07:30', '08:00', '08:45', '10:00', '11:20']
```

Cặp liền kề đầu tiên vi phạm thứ tự tăng dần là `10:00`, `07:30`: phần tử sau nhỏ hơn phần tử trước. Nối hai list đã xếp riêng không đảm bảo list kết quả được xếp.

## 2. Vị trí chèn trên list chưa xếp

Trên list chưa xếp, `bisect_left(times, "08:00")` trả 6. Trên list đã xếp đúng, nó trả 3, đúng bằng số đơn có giờ nhỏ hơn `08:00`. Trên list chưa xếp, tìm kiếm nhị phân dựa trên thứ tự sai nên vị trí 6 không đại diện cho số đơn trước 08:00. `bisect` chỉ cho kết quả có ý nghĩa khi list tăng dần.

## 3. Ngày chỉ có một kho

Nếu chỉ có một kho, ghép list đó với list rỗng vẫn giữ nguyên thứ tự tăng dần. `bisect` nhận list có thứ tự hợp lệ nên kết quả đúng. Khi ghép hai kho, thứ tự trong từng list vẫn đúng, nhưng ranh giới giữa hai phần có thể giảm (như `10:00` rồi `07:30`).

## 4. Lỗi đếm ở biên

Sau khi `load_times` sắp xếp list, dòng cũ `bisect_right(times, end) - bisect_left(times, start)` tính cả giờ đúng bằng `end`. Vì vậy các mốc cuối khung bị tính thêm, và giờ ở ranh giới bị tính ở cả khung trước lẫn khung sau.

| Giờ | `bisect_left` | `bisect_right` |
|---|---:|---:|
| `08:00` | 3 | 5 |
| `10:00` | 7 | 9 |
| `12:00` | 10 | 10 |

Với list đã xếp, biểu thức cũ đếm khung 07:00–08:00 là `5 - 0 = 5`, khung 08:00–10:00 là `9 - 3 = 6`, và khung 10:00–12:00 là `10 - 7 = 3`. Tổng là 14, lớn hơn 10 đơn: hai đơn đúng 08:00 bị tính cả ở khung đầu và khung giữa; hai đơn đúng 10:00 bị tính cả ở khung giữa và khung cuối. Dùng `bisect_left` cho cả hai đầu cho kết quả lần lượt 3, 4, 3; tổng đúng bằng 10.

## 5. Quy ước `[start, end)` và hàm bisect

Số đơn trong `[start, end)` bằng số phần tử nhỏ hơn `end` trừ số phần tử nhỏ hơn `start`. `bisect_left` trả vị trí chèn trước các phần tử bằng biên, tức số phần tử nhỏ hơn biên. Nếu đổi quy ước thành `[start, end]`, dùng `bisect_right` cho `end` để tính cả giá trị bằng `end`, và `bisect_left` cho `start` để vẫn tính giá trị bằng `start`.

## 6. Gộp bằng `sorted` hay `merge`

`sorted(kho_a + kho_b)` sắp xếp toàn bộ n+m phần tử, tốn O((n+m) log(n+m)) thời gian. Có thể dùng `heapq.merge(kho_a, kho_b)` vì hai đầu vào đã tăng dần; phép gộp tốn O(n+m) thời gian và tạo iterator, cần chuyển thành `list` để trả đúng kiểu yêu cầu. Cách hiện tại dùng `sorted` đơn giản, không sửa list đầu vào và đáp ứng đặc tả.

## 7. Độ phức tạp

`count_in_window` thực hiện hai tìm kiếm nhị phân trên n đơn, nên thời gian là O(log n); kiểm tra `start > end` là O(1). Bộ nhớ phụ của hàm là O(1).

## 8. Bộ dữ liệu thử và kết quả

| Dữ liệu thử | Kết quả mong đợi | Kết quả chạy |
|---|---|---|
| Khung rỗng: `count_in_window(times, "08:00", "08:00")` | `0` | `0` |
| Khung sai: `count_in_window(times, "10:00", "08:00")` | `Khung giờ không hợp lệ: 10:00 - 08:00` | `Khung giờ không hợp lệ: 10:00 - 08:00` |
| List rỗng: `count_in_window([], "07:00", "12:00")` | `0` | `0` |
| Hai khung liền nhau `07:00–09:00`, `09:00–12:00` trên list kịch bản | Tổng `10`, bằng độ dài list | Tổng `10`, bằng độ dài list |
| Giờ trùng đúng biên: `08:00` có 2 đơn, `10:00` có 2 đơn; đếm ba khung đã cho | `[3, 4, 3]`, tổng `10` | `[3, 4, 3]`, tổng `10` |

Đã chạy `python dem_don_khung_gio.py`; đầu ra khớp kịch bản yêu cầu. Đã chạy `pytest -q`; cả 5 test đạt.
