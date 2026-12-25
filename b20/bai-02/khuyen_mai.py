"""Nghiệp vụ bảng giá khuyến mãi Co.opmart."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Chuyển chuỗi giá hợp lệ thành số nguyên, sai thì báo ValueError."""
    message = "Giá phải là số nguyên từ 1000 đến 5000000"
    try:
        value = int(text.strip())
    except (AttributeError, ValueError):
        raise ValueError(message)
    if value < 1000 or value > 5000000:
        raise ValueError(message)
    return value


def find_index(items, name):
    """Tìm tên không phân biệt hoa thường và bỏ khoảng trắng hai đầu."""
    wanted = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == wanted:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm mới vào cuối bảng gốc."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Sản phẩm đã có: " + clean_name)
    price = check_price(price_text)
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có, giữ tên được lưu trong bảng."""
    clean_name = name.strip()
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + clean_name)
    price = check_price(price_text)
    item_name, old_price = items[index]
    items[index] = (item_name, price)
    return item_name, old_price, price


def comes_first(x, y):
    """So thứ tự giá tăng dần, rồi tên không phân biệt hoa thường."""
    if x[1] != y[1]:
        return x[1] < y[1]
    return x[0].casefold() <= y[0].casefold()


def merge_sort_items(items):
    """Merge sort đệ quy, trả list mới và không sửa list đầu vào."""
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort_items(items[:middle])
    right = merge_sort_items(items[middle:])
    merged = []
    left_index = right_index = 0
    while left_index < len(left) and right_index < len(right):
        if comes_first(left[left_index], right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def cheapest(items, k_text):
    """Trả k sản phẩm rẻ nhất theo thứ tự bảng giá."""
    try:
        k = int(k_text.strip())
    except (AttributeError, ValueError):
        k = 0
    if k < 1 or k > len(items):
        raise ValueError("Số sản phẩm phải từ 1 đến " + str(len(items)))
    return merge_sort_items(items)[:k]
