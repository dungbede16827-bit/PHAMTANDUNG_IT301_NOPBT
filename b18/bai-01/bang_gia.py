"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    try:
        price = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    # int() accepts whitespace and signs, but not decimal or non-numeric text.
    if str(price) != text.strip() or not 1000 <= price <= 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    key = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == key:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) >= 0:
        raise ValueError("Mặt hàng đã có: " + clean_name)
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    index = find_index(items, clean_name)
    if index < 0:
        raise ValueError("Không có mặt hàng " + clean_name)
    price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = price
    return items[index][0], old_price, price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    # Copy each pair so later price changes cannot mutate this returned board.
    rows = [[name, price] for name, price in items]
    count = len(rows)
    # Selection sort: compare (price, case-insensitive name) keys.
    for start in range(count - 1):
        smallest = start
        for scan in range(start + 1, count):
            if (rows[scan][1], rows[scan][0].casefold()) < (rows[smallest][1], rows[smallest][0].casefold()):
                smallest = scan
        if smallest != start:
            rows[start], rows[smallest] = rows[smallest], rows[start]
    return rows


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        k = 0
    if str(k) != k_text.strip() or not 1 <= k <= len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    return sort_by_price(items)[:k]
