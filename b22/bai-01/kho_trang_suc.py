"""Tra cứu mã sản phẩm trong kho trang sức PNJ bằng tìm kiếm nhị phân."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Chuẩn hóa và kiểm tra mã PNJ cùng bốn chữ số."""
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if (len(normalized_code) != 7 or normalized_code[:3] != "PNJ"
            or not normalized_code[3:].isdigit() or not normalized_code[3:].isascii()):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return normalized_code


def find_item(items, code):
    """Tìm nhị phân trên đoạn đóng; trả về (vị trí hoặc None, số lần xét)."""
    normalized_code = check_code(code)
    lo = 0
    hi = len(items) - 1
    checks = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        checks += 1
        current_code = items[mid][0]
        if current_code == normalized_code:
            return mid, checks
        if current_code < normalized_code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, checks


def insert_position(items, code):
    """Tìm bằng nhị phân vị trí đầu tiên có mã lớn hơn hoặc bằng code."""
    lo = 0
    hi = len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] < code:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_item(items, code, name):
    """Kiểm tra và chèn sản phẩm đúng thứ tự; trả về mã chuẩn hóa và vị trí."""
    normalized_code = check_code(code)
    position = insert_position(items, normalized_code)
    if position < len(items) and items[position][0] == normalized_code:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")
    normalized_name = name.strip() if isinstance(name, str) else ""
    if not 1 <= len(normalized_name) <= 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")
    items.insert(position, (normalized_code, normalized_name))
    return normalized_code, position
