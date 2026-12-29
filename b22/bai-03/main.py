"""Menu dòng lệnh lọc sản phẩm theo giá của Điện máy Nguyễn Kim."""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """In các sản phẩm theo thứ tự, đánh số từ 1 và in tổng số."""
    for position, (price, code, name) in enumerate(rows, 1):
        print(f"{position}. {code} | {name} | {money(price)}")
    print(f"Có {len(rows)} sản phẩm")


def filter_menu(catalog):
    """Nhận lựa chọn lọc và in kết quả; lựa chọn 4 quay về menu chính."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    try:
        choice = input("Chọn cách lọc (1-4): ").strip()
        if choice == "4":
            return
        if choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))
        elif choice == "2":
            price = check_price(input("Giá: "))
            show_rows(below(catalog, price))
        elif choice == "3":
            price = check_price(input("Giá: "))
            show_rows(at_least(catalog, price))
        else:
            print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
    except ValueError as error:
        print(f"Lỗi: {error}")
    except EOFError:
        return


def main():
    """Chạy menu đến khi người dùng thoát; lỗi thao tác không dừng chương trình."""
    catalog = make_catalog()
    codes = {product[1] for product in catalog}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            return

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                best, next_item = suggest(catalog, budget)
                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(f"Vừa túi tiền nhất: {best[1]} | {best[2]} | {money(best[0])}")
                if next_item is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(f"Rẻ nhất vượt ngân sách: {next_item[1]} | {next_item[2]} | {money(next_item[0])}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
                return
        elif choice == "4":
            try:
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, position = add_product(catalog, codes, price_text, code, name)
                print(f"Đã thêm {product[1]} ở vị trí {position + 1}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
                return
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
