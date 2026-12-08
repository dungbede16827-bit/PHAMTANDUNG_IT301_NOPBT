"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if (not isinstance(rows, int) or isinstance(rows, bool) or
            not isinstance(cols, int) or isinstance(cols, bool) or
            not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    # Tạo mới một list cho từng hàng để các hàng không dùng chung dữ liệu.
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    import re

    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")
    seat = text.strip().upper()
    match = re.fullmatch(r"([A-Z])(\d+)", seat)
    if match is None:
        raise ValueError("Ghế không hợp lệ")
    row_index = ord(match.group(1)) - ord("A")
    seat_number = int(match.group(2))
    if row_index >= len(hall) or seat_number < 1 or seat_number > len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row_index, seat_number - 1


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][seat_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][seat_index] = "."
    return seat_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    total = sum(len(row) for row in hall)
    available = sum(seat == "." for row in hall for seat in row)
    return available, total


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    if k > 10:
        return None
    # Mỗi hàng được quét đúng một lượt; khối ghế không đi qua lối giữa hai hàng.
    for row_index, row in enumerate(hall):
        run_start = None
        run_length = 0
        for seat_index, status in enumerate(row):
            if status == ".":
                if run_start is None:
                    run_start = seat_index
                run_length += 1
                if run_length == k:
                    first = f"{chr(65 + row_index)}{run_start + 1}"
                    last = f"{chr(65 + row_index)}{seat_index + 1}"
                    return first, last
            else:
                run_start = None
                run_length = 0
    return None
