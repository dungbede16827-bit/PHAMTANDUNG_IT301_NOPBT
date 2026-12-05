# Phân tích và thiết kế: ZaloPay Wallet History CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Lịch sử giao dịch hiện tại | In số dư, cách tính (`đệ quy` hoặc `vòng lặp`) và số giao dịch. Với lịch sử không quá 500 giao dịch, in thêm khoản CHI lớn nhất | Lịch sử dài hơn 500 dùng vòng lặp, tránh lỗi đệ quy; không có giao dịch CHI thì `largest_spend` trả `None` |
| 2. Nạp hoặc chi | Loại `NAP`/`CHI` và số tiền nguyên dương | Sinh mã tiếp theo rồi in `Đã ghi <mã>. Số dư: <tiền>` | Loại sai: `Lỗi: Loại phải là NAP hoặc CHI`; tiền sai: `Lỗi: Số tiền phải là số nguyên dương`; chi vượt số dư: `Lỗi: Số dư không đủ: còn <tiền>`. Lỗi không thêm giao dịch; chi bằng số dư được chấp nhận |
| 3. Nạp lịch sử dài | Không có | Thêm giao dịch giả lập đến tổng 20.006 giao dịch và in số lượng | Sau đó chức năng xem số dư tự chọn vòng lặp |
| 4. Đo hai cách | Cỡ mẫu 200, 400, 800; thử đệ quy với 5.000 | In thời gian trung bình bằng ms và kết quả thử giới hạn đệ quy | `recursion_fails(5000)` trả True khi gặp `RecursionError` |
| 5. Thoát | Lựa chọn `5` | In `Đã đăng xuất ví. Tạm biệt!` | — |
| Menu chính | Lựa chọn 1–5 | Gọi chức năng tương ứng | Khác 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bản sao lịch sử mẫu bằng `make_txs()`.
2. In menu và nhận lựa chọn; nếu sai, báo lỗi và hiển thị menu lại.
3. Xem số dư: `balance` chọn `net_rec` nếu số giao dịch không quá `RECURSION_SAFE` (500), nếu dài hơn thì chọn `net_loop`. Chỉ với lịch sử ngắn, tìm và in khoản CHI lớn nhất bằng `largest_spend`.
4. Nạp/chi: xác thực loại và số tiền; với CHI tính số dư hiện tại để đảm bảo không chi quá số dư. Chỉ khi mọi điều kiện đạt mới thêm giao dịch cùng mã tiếp theo.
5. Nạp lịch sử giả lập để đạt 20.006 giao dịch. Xem số dư sau đó dùng vòng lặp.
6. Đo hiệu năng bằng `benchmark` cho 200, 400, 800 giao dịch và kiểm tra đệ quy với 5.000. Lựa chọn thoát in lời chào rồi kết thúc.

## 3. Call stack của `net_rec`

Với ba giao dịch, lời gọi tăng chỉ số cho đến trường hợp cơ sở:

```text
net_rec(txs, 0)       # xử lý giao dịch 0, chờ net_rec(txs, 1)
└─ net_rec(txs, 1)    # xử lý giao dịch 1, chờ net_rec(txs, 2)
   └─ net_rec(txs, 2) # xử lý giao dịch 2, chờ net_rec(txs, 3)
      └─ net_rec(txs, 3)  # i == len(txs), trả 0
```

Với `n` giao dịch có tối đa `n + 1` khung lời gọi đang hoạt động (bao gồm khung cơ sở). Bộ nhớ phụ cho call stack là **O(n)**. Hàm truyền chỉ số và dùng cùng list, nên không tạo các bản sao list.

`sys.getrecursionlimit()` trên máy chạy bài: **1000**. Với 5.000 giao dịch, số khung cần thiết vượt giới hạn, Python ném `RecursionError`. Việc nâng giới hạn chỉ dời điểm lỗi; đệ quy sâu vẫn tiêu thụ stack đáng kể và có thể làm tràn stack của tiến trình. Chọn vòng lặp khi lịch sử dài giải quyết trực tiếp vấn đề và có bộ nhớ phụ O(1).

## 4. Đệ quy và vòng lặp

Đo bằng `timeit`, trung bình 20 lần gọi mỗi kích thước, trên Python **3.14** trong môi trường thực hiện bài này:

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---:|---:|---:|
| 200 | 0.017 | 0.007 |
| 400 | 0.044 | 0.013 |
| 800 | 0.101 | 0.042 |

Số đo thay đổi theo máy và tải hệ thống. Trong lần đo này, vòng lặp nhanh hơn ở cả ba cỡ. Bản đệ quy phải tạo khung hàm cho từng giao dịch và dùng O(n) stack; bản vòng lặp duyệt trực tiếp, dùng O(1) bộ nhớ phụ. Đệ quy phù hợp lịch sử ngắn và thể hiện cách giải quy nạp; vòng lặp an toàn hơn cho lịch sử dài do không phụ thuộc độ sâu stack.
