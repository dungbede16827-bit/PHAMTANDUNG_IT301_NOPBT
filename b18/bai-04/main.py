"""Vietjet Boarding CLI."""
from len_may_bay import make_passengers, check_in, sort_boarding, invite


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def show_passengers(passengers):
    """In danh sách chờ đã được xếp."""
    if not passengers:
        print("Không còn khách chờ")
        return
    for index, (ticket, group, seat) in enumerate(passengers, 1):
        print("%d. %s | %s | ghế %s" % (index, ticket, group, seat))


def main():
    """Vòng lặp menu; báo lỗi dữ liệu và tiếp tục hoạt động."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            show_passengers(sort_boarding(passengers))
        elif choice == "2":
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")
            try:
                clean_ticket = check_in(passengers, ticket, group, seat)
                print("Đã check-in " + clean_ticket)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            k_text = input("Số khách cần mời: ")
            try:
                invited = invite(passengers, k_text)
                print("Mời lên máy bay: " + ", ".join(person[0] for person in invited))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("Còn %d khách chờ. Tạm biệt!" % len(passengers))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
