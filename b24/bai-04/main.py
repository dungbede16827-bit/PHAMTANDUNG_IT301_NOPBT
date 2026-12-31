"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: index for index, code in enumerate(stock, start=1)}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            return

        if choice == "1":
            for index, code in enumerate(stock, start=1):
                print("%d. %s" % (index, code))
            print("Có %d mã" % len(stock))
        elif choice == "2":
            try:
                codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                duplicate = first_duplicate(codes)
                if duplicate is None:
                    print("Lô %d mã: không có mã lặp" % len(codes))
                else:
                    first_position, repeated_position = duplicate
                    print("Lô %d mã: mã thứ %d lặp lại mã thứ %d (%s)" % (
                        len(codes), repeated_position, first_position, codes[first_position - 1]))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            try:
                # Phân tích toàn bộ trước khi nhập để lô sai không làm đổi hệ thống.
                codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                old_stock_size = len(stock)
                added_count, skipped_codes = import_batch(stock, known, codes)
                print("Đã nhập %d mã, bỏ %d mã trùng" % (added_count, len(skipped_codes)))
                if skipped_codes:
                    print("Mã bị bỏ: %s" % ", ".join(skipped_codes))
                # Chỉ mã vừa được thêm mới có vị trí mới trong hệ thống.
                for index, code in enumerate(stock[old_stock_size:], start=old_stock_size + 1):
                    positions[code] = index
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            try:
                code = input("Mã đơn: ")
                position = position_of(positions, code)
                normalized_code = code.strip().upper()
                if position is None:
                    print("Chưa có mã %s" % normalized_code)
                else:
                    print("Mã %s ở vị trí %d" % (normalized_code, position))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
