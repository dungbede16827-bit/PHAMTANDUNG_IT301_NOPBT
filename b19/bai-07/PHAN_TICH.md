# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

Ghi tắt theo mã (giá): FT101(250), FT108(290), FT102(310), FT103(250), FT110(275), FT105(290).

```text
[101, 108, 102, 103, 110, 105]
├─ [101, 108, 102]
│  ├─ [101]
│  └─ [108, 102]
│     ├─ [108]
│     └─ [102]
│     └─ trộn: [108, 102]
│  └─ trộn: [101, 108, 102]
└─ [103, 110, 105]
   ├─ [103]
   └─ [110, 105]
      ├─ [110]
      └─ [105]
      └─ trộn: [110, 105]
   └─ trộn: [103, 110, 105]
trộn cuối: [103, 101, 110, 105, 108, 102]
```

Các lần trộn theo giá là: FT108(290) với FT102(310) thành `[FT108, FT102]`; FT101(250) với dãy đó thành `[FT101, FT108, FT102]`; FT110(275) với FT105(290) thành `[FT110, FT105]`; FT103(250) với dãy đó thành `[FT103, FT110, FT105]`; trộn hai nửa cho kết quả lỗi `[FT103, FT101, FT110, FT105, FT108, FT102]`.

FT103 bị đưa lên trước FT101 ở lần trộn cuối. Hai giá đều 250 nên điều kiện `key(left[i]) < key(right[j])` là sai; nhánh `else` lấy phần tử phải FT103 trước.

## 2. Tính ổn định và dấu so sánh

Phép xếp ổn định là phép xếp giữ nguyên thứ tự ban đầu của các phần tử có khóa bằng nhau. Vì đầu vào đã theo giờ tăng, giữ thứ tự này trong nhóm cùng giá sẽ giữ chuyến sớm trước. Ngay trong vòng trộn, khi khóa trái bằng khóa phải phải lấy phần tử trái trước. Do đó dùng `<=`; dùng `<` khiến trường hợp bằng nhau rơi vào nhánh phải và làm mất ổn định.

Khi mọi giá khác nhau không có khóa bằng nhau để làm lộ lỗi ổn định, nên thứ tự giá vẫn đúng dù dùng `<`.

## 3. Giá trị k

Với danh sách đã xếp `[FT101, FT103, FT110, FT108, FT105, FT102]`, `ranked[:-1]` (k = -1) là `[FT101, FT103, FT110, FT108, FT105]`, tức bỏ phần tử cuối chứ không trả rỗng. `ranked[:0]` là `[]`. Cần kiểm tra `if k <= 0: return []` trước khi xếp và cắt danh sách.

## 4. Dùng `sorted` thay thế

`sorted(trips, key=lambda t: t[1])` có giữ thứ tự cùng giá vì `sorted` của Python là ổn định. Do list vào đã theo giờ, các chuyến cùng giá sẽ vẫn theo giờ sớm trước. Tuy nhiên yêu cầu bài này là tự dùng merge sort, không dùng `sorted` trong phần sửa.

## 5. Độ phức tạp và cách tối ưu khi k nhỏ

Merge sort sắp n chuyến mất O(n log n) thời gian. Bản cài đặt này tạo các list con và list trộn, bộ nhớ phụ O(n) ở mức cao nhất. `cheapest` hiện sắp toàn bộ rồi lấy k phần tử đầu. Nếu k rất nhỏ và n lớn, có thể dùng một cấu trúc giữ k chuyến tốt nhất khi duyệt một lần, thay vì sắp toàn bộ n chuyến; khi bằng giá cần giữ thứ tự đầu vào.

## 6. Bộ dữ liệu thử

Kết quả thực tế sau khi sửa (mã chuyến):

| Trường hợp | Đầu vào | Kết quả mong đợi | Kết quả chạy |
|---|---|---|---|
| k = 0 | Sáu chuyến mẫu, k=0 | `[]` | `[]` |
| k lớn hơn số chuyến | Sáu chuyến mẫu, k=10 | `[FT101, FT103, FT110, FT108, FT105, FT102]` | `[FT101, FT103, FT110, FT108, FT105, FT102]` |
| List rỗng | `[]`, k=3 | `[]` | `[]` |
| Ba chuyến cùng giá | `[('05:00', 250, 'A'), ('06:00', 250, 'B'), ('07:00', 250, 'C')]`, k=3 | `[A, B, C]` | `[A, B, C]` |

Ở ca cuối, merge sort giữ thứ tự giờ đầu vào khi giá bằng nhau.
