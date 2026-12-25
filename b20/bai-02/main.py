"""Menu dòng lệnh bảng giá khuyến mãi Co.opmart."""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách sản phẩm có đánh số."""
    for index, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (index, name, price))


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    items = make_items()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_rows(merge_sort_items(items))
            elif choice == "2":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
                clean_name = add_item(items, name, price_text)
                print("Đã thêm " + clean_name)
            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá mới (đồng): ")
                clean_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (clean_name, old_price, new_price))
            elif choice == "4":
                k_text = input("Nhập k: ")
                show_rows(cheapest(items, k_text))
            elif choice == "5":
                print("Đang có %d sản phẩm. Tạm biệt!" % len(items))
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
