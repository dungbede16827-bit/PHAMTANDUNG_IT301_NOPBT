# Phân tích lỗi: gom chuyến theo quận

## 1. Chạy tay kịch bản (mã hiện tại)

Trong mã cũ, `Ba Đình`, `Cầu Giấy` và `Hai Bà Trưng` cùng trỏ tới một list (gọi là L). Chuyến ở quận theo dõi nào cũng được thêm vào L. Chuyến ngoài danh sách thì gán `"Khác"` thành list mới, ghi đè list `"Khác"` trước đó.

| Chuyến | groups sau chuyến (các quận theo dõi đều cùng list) |
|---|---|
| CX101, Ba Đình | Ba Đình/Cầu Giấy/Hai Bà Trưng → [CX101] |
| CX102, Cầu Giấy | Ba Đình/Cầu Giấy/Hai Bà Trưng → [CX101, CX102] |
| CX103, Ba Đình | Ba Đình/Cầu Giấy/Hai Bà Trưng → [CX101, CX102, CX103] |
| CX104, Long Biên | như trên; Khác → [CX104] |
| CX105, Cầu Giấy | Ba Đình/Cầu Giấy/Hai Bà Trưng → [CX101, CX102, CX103, CX105]; Khác → [CX104] |
| CX106, Ba Đình | Ba Đình/Cầu Giấy/Hai Bà Trưng → [CX101, CX102, CX103, CX105, CX106]; Khác → [CX104] |
| CX107, Gia Lâm | như trên; Khác → [CX107] (CX104 đã bị ghi đè) |

Sau chuyến cuối có 2 đối tượng list khác nhau trong dict: list L dùng chung bởi ba khóa theo dõi, và list mới [CX107] của `"Khác"`. Dùng `id(groups[d])` cho ba quận theo dõi sẽ cho cùng một giá trị; `id(groups["Khác"])` khác. Trong quá trình chạy, mỗi lần gán lại `"Khác"` lại tạo list mới.

## 2. Vì sao các quận dùng chung list

`dict.fromkeys(districts, [])` gán cùng một đối tượng list làm giá trị cho tất cả khóa. `append` sửa list đó tại chỗ, nên thay đổi hiện ra qua mọi khóa. Khởi tạo riêng mỗi list bằng `{district: [] for district in districts}`.

## 3. Lỗi của khóa "Khác"

`groups["Khác"] = [code]` tạo list mới và thay giá trị cũ mỗi lần gặp chuyến không theo dõi. Dùng `groups.setdefault("Khác", []).append(code)` để tạo list ở lần đầu rồi thêm tiếp vào list đó. Có thể dùng `if "Khác" not in groups: groups["Khác"] = []` rồi `groups["Khác"].append(code)`; hai cách đều O(1) trung bình mỗi chuyến và O(n) tổng cho n chuyến. `setdefault` ngắn gọn; cách `if` cũng có cùng độ phức tạp Big-O.

## 4. max(groups, key=len) so sánh gì

`max(groups, key=len)` duyệt các khóa dict và so `len` của mỗi khóa, tức độ dài tên quận chứ không phải số chuyến. Với kịch bản, `Hai Bà Trưng` dài nhất nên bị chọn dù list chuyến rỗng. Cần duyệt `groups.items()`, so `len(codes)`, và chỉ cập nhật khi số chuyến lớn hơn số lớn nhất hiện tại.

## 5. Quy tắc khi bằng nhau

Vòng lặp bắt đầu từ khóa đầu tiên và chỉ cập nhật khi `len(codes) > max_trips`, nên khi bằng nhau quận xuất hiện trước được giữ lại. Nếu dùng `>=`, khóa xuất hiện sau sẽ thay khóa trước; ví dụ hai quận hòa thì chọn quận đứng sau trong dict. Quy tắc hòa cần được xác định để kết quả điều xe ổn định và có thể dự đoán.

## 6. Độ phức tạp

Với n chuyến và k quận theo dõi, khởi tạo dict tốn O(k); kiểm tra `district in groups` tốn O(1) trung bình mỗi chuyến, nên gom nhóm tổng cộng O(n + k) trung bình (worst-case tra dict có thể O(k) mỗi lần). Không cần quét `districts` bằng `district in districts`, vốn O(k) mỗi chuyến; dict vừa hỗ trợ kiểm tra trung bình O(1), vừa là nơi chứa các nhóm.

## 7. Thứ tự khóa

Dict giữ thứ tự chèn. Các quận theo dõi được thêm theo đúng thứ tự `districts`; `"Khác"` chỉ được thêm ở lần đầu gặp chuyến ngoài danh sách nên luôn ở sau các quận theo dõi. Không cần sắp xếp.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `trips=[]`, `districts=["A", "B"]` | `{"A": [], "B": []}`; đông nhất là `A` theo thứ tự hòa | Đạt |
| `trips=[("1", "X"), ("2", "Y")]`, `districts=["A"]` | `A: []`, `Khác: ["1", "2"]`; đông nhất `Khác` | Đạt |
| `trips=[("1", "X")]`, `districts=[]` | `Khác: ["1"]`; đông nhất `Khác` | Đạt |
| `trips=[("1", "A"), ("2", "B")]`, `districts=["A", "B"]` | mỗi quận một chuyến; đông nhất `A` vì hòa và đứng trước | Đạt |
| `trips=[("1", "Quận Dài Nhất"), ("2", "A"), ("3", "A")]`, `districts=["Quận Dài Nhất", "A"]` | đông nhất `A` (2 chuyến), dù tên quận đầu dài hơn | Đạt |
