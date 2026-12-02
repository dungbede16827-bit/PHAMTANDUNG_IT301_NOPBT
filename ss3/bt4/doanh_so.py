# doanh_so.py
# Cac ham nghiep vu khong goi input() va print().

def make_staff():
    return [
        ["NV01", "Nguyễn Hải", 120],
        ["NV02", "Trần Mai", 95],
        ["NV03", "Lê Phong", 150],
        ["NV04", "Phạm Quỳnh", 95],
        ["NV05", "Đỗ Khoa", 60]
    ]


def add_sales(staff, staff_id, amount):
    if not isinstance(amount, int) or amount <= 0:
        return "Lỗi: Doanh số phải là số nguyên dương"
    for person in staff:
        if person[0] == staff_id:
            person[2] += amount
            return None
    return f"Lỗi: Không có nhân viên {staff_id}"


def remove_staff(staff, staff_id):
    for index in range(len(staff)):
        if staff[index][0] == staff_id:
            staff.pop(index)
            return None
    return f"Lỗi: Không có nhân viên {staff_id}"


def best_and_worst(staff):
    if len(staff) == 0:
        return None, None
    best = staff[0]
    worst = staff[0]
    for person in staff[1:]:
        if person[2] > best[2]:
            best = person
        if person[2] < worst[2]:
            worst = person
    return best, worst


def count_kpi(staff, threshold):
    if not isinstance(threshold, int) or threshold <= 0:
        return None
    count = 0
    for person in staff:
        if person[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    if len(staff) == 0:
        return None
    total = 0
    for person in staff:
        total += person[2]
    return total / len(staff)
