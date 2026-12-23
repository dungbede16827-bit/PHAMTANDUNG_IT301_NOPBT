"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    value = text.strip() if isinstance(text, str) else ""
    parts = value.split("-")
    if len(parts) != 3 or any(len(part) != size or not part.isdigit() for part, size in zip(parts, (4, 2, 2))):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    year, month, day = map(int, parts)
    if not 2020 <= year <= 2040 or not 1 <= month <= 12 or not 1 <= day <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return value


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    clean_code = code.strip().upper()
    clean_drug = drug.strip()
    if not clean_code:
        raise ValueError("Mã lô không được để trống")
    if any(lot[0].upper() == clean_code for lot in lots):
        raise ValueError("Mã lô đã có: " + clean_code)
    if not clean_drug:
        raise ValueError("Tên thuốc không được để trống")
    date = check_date(date_text)
    lots.append([clean_code, clean_drug, date])
    return clean_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    # Shallow list copy is enough because this algorithm only reorders records.
    rows = [lot[:] for lot in lots]
    for index in range(1, len(rows)):
        current = rows[index]
        current_key = (current[2], current[0])
        position = index - 1
        while position >= 0 and (rows[position][2], rows[position][0]) > current_key:
            rows[position + 1] = rows[position]
            position -= 1
        rows[position + 1] = current
    return rows


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    first = sort_by_expiry(lots)[0]
    # Remove the source record after locating the earliest expiry and code.
    for index, lot in enumerate(lots):
        if lot[0] == first[0]:
            return lots.pop(index)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    rows = sort_by_expiry(lots)
    return [lot for lot in rows if lot[2] < today]
