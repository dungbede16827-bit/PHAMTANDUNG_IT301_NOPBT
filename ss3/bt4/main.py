# main.py
from doanh_so import make_staff, add_sales, remove_staff, best_and_worst, count_kpi, average_sales


def show_staff(staff):
    if len(staff) == 0:
        print("Chưa có nhân viên nào.")
        return
    for index, person in enumerate(staff, start=1):
        print(f"{index}. {person[0]} | {person[1]} | {person[2]} triệu")


def get_sales(person):
    
    return person[2]


def show_ranked_staff(staff):
    if len(staff) == 0:
        print("Chưa có nhân viên nào.")
        return
    
    ranked_staff = sorted(staff, key=get_sales, reverse=True)
    for index, person in enumerate(ranked_staff, start=1):
        print(f"{index}. {person[0]} | {person[1]} | {person[2]} triệu")


def view_menu(staff):
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ")
    if choice == "1":
        show_staff(staff)
    elif choice == "2":
        show_ranked_staff(staff)
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn cập nhật: ")
    if choice == "1":
        staff_id = input("Mã nhân viên: ").strip().upper()
        amount_text = input("Doanh số đơn mới (triệu): ").strip()
        if not amount_text.isdigit() or int(amount_text) <= 0:
            print("Lỗi: Doanh số phải là số nguyên dương.")
            return
        message = add_sales(staff, staff_id, int(amount_text))
        if message is not None:
            print(message)
        else:
            print("Đã cập nhật doanh số.")
    elif choice == "2":
        staff_id = input("Mã nhân viên cần xóa: ").strip().upper()
        message = remove_staff(staff, staff_id)
        if message is not None:
            print(message)
        else:
            print("Đã xóa nhân viên.")
    else:
        print("Lựa chọn không hợp lệ.")


def show_best_and_worst(staff):
    if len(staff) == 0:
        print("Chưa có nhân viên nào.")
        return
    best, worst = best_and_worst(staff)
    print(f"Cao nhất: {best[0]} | {best[1]} | {best[2]} triệu")
    print(f"Thấp nhất: {worst[0]} | {worst[1]} | {worst[2]} triệu")


def statistics_menu(staff):
    if len(staff) == 0:
        print("Chưa có nhân viên nào.")
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ")
    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ").strip()
        if not threshold_text.isdigit() or int(threshold_text) <= 0:
            print("Lỗi: Ngưỡng KPI phải là số nguyên dương.")
            return
        threshold = int(threshold_text)
        count = count_kpi(staff, threshold)
        print(f"Đạt KPI {threshold} triệu: {count}/{len(staff)} nhân viên.")
    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f} triệu".replace(".", ","))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff = make_staff()
    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            show_best_and_worst(staff)
        elif choice == "4":
            statistics_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
