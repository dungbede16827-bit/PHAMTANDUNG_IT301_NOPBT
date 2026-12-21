"""Menu dòng lệnh quản lý thẻ thành viên WinMart."""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel


def show_menu():
    """In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Chạy vòng lặp menu; lỗi một thao tác không làm dừng chương trình."""
    members = make_members()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break
        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                points = find_member(members, phone)
                normalized = phone.replace(" ", "").replace(".", "")
                print(f"Thành viên {normalized}: {points} điểm")
            elif choice == "2":
                phone = register(members, input("Số điện thoại: "))
                print(f"Đã đăng ký {phone}, điểm: 0")
            elif choice == "3":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền hóa đơn: ")
                earned, total = add_points(members, phone, amount)
                print(f"Cộng {earned} điểm. Tổng: {total} điểm")
            elif choice == "4":
                phone = input("Số điện thoại: ")
                points = input("Số điểm đổi: ")
                remaining = redeem(members, phone, points)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            elif choice == "5":
                phone = input("Số điện thoại: ")
                removed_points = cancel(members, phone)
                normalized = phone.replace(" ", "").replace(".", "")
                print(f"Đã hủy thẻ {normalized} ({removed_points} điểm bị hủy)")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
