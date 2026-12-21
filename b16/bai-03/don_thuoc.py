"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""
import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """Phân tích các dòng thuốc, chuẩn hóa mã và từ chối dòng sai/thuốc lặp."""
    parsed = []
    seen = set()
    for raw_item in text.split(","):
        item = raw_item.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+x\s*([0-9]+)", item, re.IGNORECASE)
        if match is None or not 1 <= int(match.group(2)) <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        medicine = match.group(1).upper()
        quantity = int(match.group(2))
        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")
        seen.add(medicine)
        parsed.append((medicine, quantity))
    return parsed


def add_order(book, phone_text, items_text):
    """Kiểm tra dữ liệu rồi tạo đơn mới; trả mã DTxxxx."""
    phone = phone_text.replace(" ", "")
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    items = parse_items(items_text)
    order_id = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo."""
    phone = phone_text.replace(" ", "")
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """Trả thuốc có tổng số lượng lớn nhất; hòa thì giữ thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}
    for order_id in order_ids:
        for medicine, quantity in book["orders"][order_id]["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity
    return max(totals.items(), key=lambda entry: entry[1])


def cancel_order(book, order_text):
    """Hủy đơn và trả số điện thoại của khách."""
    order_id = order_text.strip().upper()
    order = book["orders"].pop(order_id, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")
    phone = order["phone"]
    phone_orders = book["by_phone"][phone]
    phone_orders.remove(order_id)
    if not phone_orders:
        del book["by_phone"][phone]
    return phone
