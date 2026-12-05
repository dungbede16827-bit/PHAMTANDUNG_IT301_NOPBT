"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee."""
from tich_diem import add_bill, count_big, largest, make_bills, money, tier, total_points


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """In lịch sử và điểm; với lịch sử trống báo chưa có hóa đơn."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Nhận ngưỡng hợp lệ rồi in số hóa đơn đạt ngưỡng."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    try:
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    amount_count = count_big(bills, threshold)
    print(f"Có {amount_count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Lặp menu cho đến khi người dùng chọn thoát."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amount_text = input("Số tiền hóa đơn (đồng): ")
            try:
                amount = add_bill(bills, amount_text)
                points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            amount = largest(bills)
            if amount is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(amount)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
