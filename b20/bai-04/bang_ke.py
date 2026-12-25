"""Bảng kê bưu phẩm trong ngày của Viettel Post."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: bưu phẩm đã xếp giờ tại từng bưu cục."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Kiểm tra và trả giờ HH:MM từ 06:00 đến 21:00."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm cuối bưu cục; kiểm tra theo thứ tự nghiệp vụ."""
    try:
        office_number = int(office_text.strip())
    except (AttributeError, ValueError):
        office_number = 0
    if office_number < 1 or office_number > len(offices):
        raise ValueError("Bưu cục phải từ 1 đến " + str(len(offices)))

    clean_code = code.strip().upper()
    if len(clean_code) != 6 or clean_code[:2] != "VP" or not clean_code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")
    for _, parcels in offices:
        if any(existing_code.casefold() == clean_code.casefold() for _, existing_code in parcels):
            raise ValueError("Mã bưu phẩm đã có: " + clean_code)

    clean_time = check_time(time_text)
    office_name, parcels = offices[office_number - 1]
    if parcels and clean_time < parcels[-1][0]:
        raise ValueError("Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (" + parcels[-1][0] + ")")
    parcels.append((clean_time, clean_code))
    return clean_code, office_name


def merge_two(left, right):
    """Trộn ổn định hai list; khi bằng giờ lấy phần tử left trước."""
    merged = []
    left_index = right_index = comparisons = 0
    while left_index < len(left) and right_index < len(right):
        comparisons += 1
        if left[left_index][0] <= right[right_index][0]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged, comparisons


def merge_all(offices):
    """Trộn tuần tự từng bưu cục, giữ ưu tiên bưu cục đứng trước."""
    result = []
    total_comparisons = 0
    for _, parcels in offices:
        # Sao chép từng nguồn để kết quả không trỏ vào list bưu cục.
        result, comparisons = merge_two(result, list(parcels))
        total_comparisons += comparisons
    return result, total_comparisons


def in_window(offices, start_text, end_text):
    """Trả các bưu phẩm trong khung giờ đóng [start, end]."""
    start_time = check_time(start_text)
    end_time = check_time(end_text)
    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
    rows, _ = merge_all(offices)
    return [parcel for parcel in rows if start_time <= parcel[0] <= end_time]
