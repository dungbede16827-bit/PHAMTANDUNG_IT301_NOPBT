"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ."""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Lặp menu; báo lỗi thao tác và tiếp tục cho đến khi người dùng thoát."""
    items = make_stock()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu đầu vào đóng giữa chừng.
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            return

        if choice == "1":
            for position, (code, name) in enumerate(items):
                print(f"{position}. {code} | {name}")
        elif choice == "2":
            try:
                entered_code = input("Mã sản phẩm: ")
                code = check_code(entered_code)
                position, checks = find_item(items, code)
                if position is None:
                    print(f"Không có {code} ({checks} lần xét)")
                else:
                    name = items[position][1]
                    print(f"Tìm thấy {code} | {name} ở vị trí {position} ({checks} lần xét)")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                return
        elif choice == "3":
            try:
                entered_code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                code, position = add_item(items, entered_code, name)
                print(f"Đã thêm {code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                return
        elif choice == "4":
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
