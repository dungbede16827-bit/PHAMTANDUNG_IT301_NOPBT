"""WinMart Member Points: tra cứu và quản lý điểm thành viên."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Kiểm tra số đã chuẩn hóa; sai thì ném ValueError."""
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")


def find_member(members, text):
    """Trả điểm thành viên hoặc ném ValueError nếu số không hợp lệ/không có."""
    phone = normalize_phone(text)
    check_phone(phone)
    try:
        return members[phone]
    except KeyError:
        raise ValueError(f"Không có thành viên {phone}") from None


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm và trả số đã chuẩn hóa."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def add_points(members, text, amount_text):
    """Cộng điểm theo hóa đơn; trả (điểm cộng, tổng điểm)."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên") from None
    if amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    earned = amount // 1000
    members[phone] += earned
    return earned, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm hợp lệ và trả số điểm còn lại."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    try:
        points = int(points_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số điểm đổi phải là số nguyên dương") from None
    if points <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if points > members[phone]:
        raise ValueError(f"Không đủ điểm (hiện có {members[phone]})")
    members[phone] -= points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ và trả số điểm đã bị hủy."""
    phone = normalize_phone(text)
    check_phone(phone)
    try:
        return members.pop(phone)
    except KeyError:
        raise ValueError(f"Không có thành viên {phone}") from None
