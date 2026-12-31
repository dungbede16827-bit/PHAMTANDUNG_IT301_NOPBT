"""Chương trình menu dòng lệnh ghép sách theo phiếu quà tặng Fahasa. Chạy: python main.py"""
from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    """Có sẵn. In kết quả cho một phiếu."""
    if pair is None:
        print("Phiếu %s: không có hai cuốn nào vừa đúng" % money(voucher))
    else:
        print("Phiếu %s: %s %s + %s %s" % (money(voucher), pair[0][0], pair[0][1], pair[1][0], pair[1][1]))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    books = make_books()
    codes = {book[0] for book in books}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Kết thúc gọn nếu luồng nhập đã đóng.
            print("Kho có %d cuốn. Tạm biệt!" % len(books))
            return

        if choice == "1":
            for index, book in enumerate(books, start=1):
                print("%d. %s | %s | %s" % (index, book[0], book[1], money(book[2])))
            print("Có %d cuốn" % len(books))
        elif choice == "2":
            try:
                voucher = check_amount(input("Giá trị phiếu: "))
                show_pair(voucher, find_pair(books, voucher))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            try:
                text = input("Các giá trị phiếu (ngăn cách bằng dấu chấm phẩy): ")
                for voucher, pair in find_many(books, text):
                    show_pair(voucher, pair)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            try:
                code = input("Mã sách: ")
                name = input("Tên sách: ")
                price_text = input("Giá sách: ")
                book = add_book(books, codes, code, name, price_text)
                print("Đã thêm %s | %s | %s" % (book[0], book[1], money(book[2])))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            print("Kho có %d cuốn. Tạm biệt!" % len(books))
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
