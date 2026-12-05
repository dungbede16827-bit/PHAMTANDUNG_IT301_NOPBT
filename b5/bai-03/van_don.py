"""Nghiệp vụ kiểm tra và nhận mã vận đơn J&T Express."""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [parcel[:] for parcel in SAMPLE_PARCELS]


def clean(text):
    """Bỏ khoảng trắng và gạch ngang, đổi chữ thành hoa bằng đệ quy."""
    if not text:
        return ""
    first = text[0]
    rest = clean(text[1:])
    if first.isspace() or first == "-":
        return rest
    return first.upper() + rest


def luhn_sum(digits, double):
    """Cộng các chữ số Luhn từ cuối chuỗi về đầu bằng đệ quy."""
    if not digits:
        return 0
    digit = ord(digits[-1]) - ord("0")
    value = digit * 2 if double else digit
    if value > 9:
        value -= 9
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho đúng 9 chữ số đầu."""
    return (10 - luhn_sum(body, True) % 10) % 10


def normalize(text):
    """Làm sạch rồi kiểm tra cấu trúc JT và 10 chữ số."""
    code = clean(text)
    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit() or not code[2:].isascii():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    """Kiểm tra chữ số cuối của mã đã đúng cấu trúc."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Lọc đệ quy các mã sai, giữ chuỗi gốc sau khi bỏ khoảng trắng hai đầu."""
    if not codes:
        return []
    raw_code = codes[0].strip()
    try:
        normalized_code = normalize(raw_code)
        is_bad = not is_valid(normalized_code)
    except ValueError:
        is_bad = True
    remaining_bad = invalid_codes(codes[1:])
    return ([raw_code] if is_bad else []) + remaining_bad


def receive(parcels, code_text, name):
    """Xác thực và thêm đơn mới; dữ liệu lỗi không làm đổi danh sách."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")
    # Kiểm tra trùng sau khi chuẩn hóa, không phụ thuộc cách nhập của nhân viên.
    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")
    parcel = [code, clean_name]
    parcels.append(parcel)
    return parcel
