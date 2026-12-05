"""Nghiệp vụ thẻ thành viên Highlands Coffee."""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. Định dạng tiền đồng, ví dụ 120000 thành 120.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tính điểm đệ quy, mỗi hóa đơn cho số tiền // 10000 điểm."""
    if not bills:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm đệ quy số hóa đơn đạt ngưỡng."""
    if not bills:
        return 0
    return (1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy; lịch sử rỗng trả None."""
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    rest_largest = largest(bills[1:])
    return bills[0] if bills[0] >= rest_largest else rest_largest


def add_bill(bills, amount_text):
    """Thêm hóa đơn hợp lệ vào cuối lịch sử; lỗi không làm đổi lịch sử."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(error_message)
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Trả hạng thẻ theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
