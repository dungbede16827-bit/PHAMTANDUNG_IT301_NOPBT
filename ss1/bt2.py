# Sai số trang: Dùng n_orders // size khiến mất phần dư, làm thiếu trang cuối.

#  Sai vị trí bắt đầu: Dùng page * size thay vì (page - 1) * size, khiến trang 1 bỏ qua 3 đơn mới nhất.

#  Không kiểm tra trang hợp lệ: Không chặn page = 0 nên vẫn hiển thị đơn hàng.
#  Tốn bộ nhớ: Dùng orders[::-1] tạo bản sao toàn bộ danh sách, gây tốn RAM khi khách có nhiều đơn.


def total_pages(n_orders, size):
    if size <= 0:
        return 0

    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    result = []

    if page < 1 or page > total_pages(len(orders), size):
        return result

    i = len(orders) - 1 - (page - 1) * size

    while i >= 0 and len(result) < size:
        result.append(orders[i])
        i -= 1

    return result


orders = [
    "DH8001", "DH8002", "DH8003",
    "DH8004", "DH8005", "DH8006", "DH8007"
]

print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))
print("Số trang của 6 đơn:", total_pages(6, 3),
      "| của 0 đơn:", total_pages(0, 3))
