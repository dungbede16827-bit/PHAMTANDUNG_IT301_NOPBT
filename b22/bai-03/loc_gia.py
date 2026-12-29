"""Lọc sản phẩm theo giá; danh mục luôn xếp theo (giá, mã)."""
from bisect import bisect_left


def make_catalog():
    """Có sẵn. Dữ liệu mẫu: list (giá, mã, tên) đã xếp theo (giá, mã)."""
    return [(2490000, "NK1007", "Nồi chiên không dầu"), (3990000, "NK1002", "Máy lọc không khí"),
            (3990000, "NK1005", "Lò vi sóng"), (6490000, "NK1001", "Máy giặt 8kg"), (8990000, "NK1004", "Tủ lạnh 300L"),
            (8990000, "NK1008", "Điều hòa 1HP"), (12990000, "NK1003", "Tivi 55 inch"), (24990000, "NK1006", "Laptop văn phòng")]


def money(value):
    """Có sẵn. 3990000 -> "3.990.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Giá là số nguyên từ 0 đến 200000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(t)


def in_range(catalog, low, high):
    """Trả list mới chứa giá trong [low, high], dùng hai mốc bisect và lát cắt."""
    if low > high:
        raise ValueError(f"Khoảng giá không hợp lệ: {money(low)} - {money(high)}")
    start = bisect_left(catalog, (low,))
    end = bisect_left(catalog, (high + 1,))
    return catalog[start:end]


def below(catalog, price):
    """Trả list mới chứa sản phẩm có giá nhỏ hơn price."""
    end = bisect_left(catalog, (price,))
    return catalog[:end]


def at_least(catalog, price):
    """Trả list mới chứa sản phẩm có giá lớn hơn hoặc bằng price."""
    start = bisect_left(catalog, (price,))
    return catalog[start:]


def suggest(catalog, budget):
    """Trả sản phẩm đắt nhất <= budget và sản phẩm rẻ nhất > budget."""
    split = bisect_left(catalog, (budget + 1,))
    best = catalog[split - 1] if split > 0 else None
    next_item = catalog[split] if split < len(catalog) else None
    return best, next_item


def add_product(catalog, codes, price_text, code, name):
    """Kiểm tra và chèn sản phẩm theo (giá, mã), đồng thời cập nhật tập mã."""
    price = check_price(price_text)
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if (len(normalized_code) != 6 or normalized_code[:2] != "NK"
            or not normalized_code[2:].isdigit() or not normalized_code[2:].isascii()):
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")
    if normalized_code in codes:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")
    normalized_name = name.strip() if isinstance(name, str) else ""
    if not 1 <= len(normalized_name) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    position = bisect_left(catalog, (price, normalized_code))
    product = (price, normalized_code, normalized_name)
    catalog.insert(position, product)
    codes.add(normalized_code)
    return product, position
