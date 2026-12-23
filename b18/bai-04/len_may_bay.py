"""Quản lý danh sách chờ lên máy bay Vietjet Air."""


GROUPS = ("Hỗ trợ đặc biệt", "SkyBoss", "Thường")
GROUP_RANK = {"hỗ trợ đặc biệt": 0, "skyboss": 1, "thường": 2}


def make_passengers():
    """Có sẵn. Sáu khách ban đầu theo thứ tự check-in."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def check_ticket(ticket):
    """Chuẩn hóa và kiểm tra mã vé VJ cùng bốn chữ số."""
    value = ticket.strip().upper() if isinstance(ticket, str) else ""
    if len(value) != 6 or value[:2] != "VJ" or not value[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    return value


def check_group(group):
    """Chuẩn hóa nhóm về cách viết hiển thị chính thức."""
    value = group.strip().casefold() if isinstance(group, str) else ""
    for official in GROUPS:
        if value == official.casefold():
            return official
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_seat(seat):
    """Chuẩn hóa ghế thành hàng hai chữ số và chữ A-F viết hoa."""
    value = seat.strip().upper() if isinstance(seat, str) else ""
    if len(value) < 2 or value[-1] not in "ABCDEF" or not value[:-1].isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(value[:-1])
    if not 1 <= row <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return "%d%s" % (row, value[-1])


def boarding_key(passenger):
    """Khóa nhóm tăng, hàng giảm (đổi dấu), chữ ghế tăng."""
    ticket, group, seat = passenger
    row = int(seat[:-1])
    return GROUP_RANK[group.casefold()], -row, seat[-1]


def check_in(passengers, ticket, group, seat):
    """Kiểm tra và thêm khách; trả về mã vé chuẩn hóa."""
    clean_ticket = check_ticket(ticket)
    if any(person[0] == clean_ticket for person in passengers):
        raise ValueError("Hành khách đã check-in: " + clean_ticket)
    clean_group = check_group(group)
    clean_seat = check_seat(seat)
    if any(person[2].casefold() == clean_seat.casefold() for person in passengers):
        raise ValueError("Ghế " + clean_seat + " đã có người")
    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def sort_boarding(passengers):
    """Trả bản sao xếp thứ tự lên máy bay bằng Insertion sort."""
    rows = [person[:] for person in passengers]
    for index in range(1, len(rows)):
        current = rows[index]
        current_key = boarding_key(current)
        position = index - 1
        while position >= 0 and boarding_key(rows[position]) > current_key:
            rows[position + 1] = rows[position]
            position -= 1
        rows[position + 1] = current
    return rows


def invite(passengers, k_text):
    """Mời và xóa k khách đầu danh sách; trả các khách đã mời."""
    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        k = 0
    if str(k) != k_text.strip() or not 1 <= k <= len(passengers):
        raise ValueError("Số khách phải từ 1 đến %d" % len(passengers))
    ordered = sort_boarding(passengers)
    invited = [person[:] for person in ordered[:k]]
    invited_tickets = {person[0] for person in invited}
    passengers[:] = [person for person in passengers if person[0] not in invited_tickets]
    return invited
