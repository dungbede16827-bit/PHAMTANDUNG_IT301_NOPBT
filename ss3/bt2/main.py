
from kho_sach import (
    make_books,
    format_money,
    get_stock_info,
    import_book,
    sell_book,
    get_top_books
)



def show_menu():
    print("\n===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")



def main():
    kho_sach = make_books()

    while True:
        show_menu()

        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon not in ["1", "2", "3", "4", "5"]:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if lua_chon == "1":
            ket_qua, so_dau_sach, tong_cuon, tong_gia_tri = (
                get_stock_info(kho_sach)
            )

            for dong in ket_qua:
                print(dong)

            print(
                f"Tổng: {so_dau_sach} đầu sách, "
                f"{tong_cuon} cuốn, "
                f"trị giá {format_money(tong_gia_tri)}đ"
            )

     
        elif lua_chon == "2":
            ma = input("Mã sách: ").strip().upper()

            
            sach_cu = None

            for sach in kho_sach:
                if sach[0].upper() == ma:
                    sach_cu = sach
                    break

            if sach_cu is not None:
                print(
                    f"Mã đã có: {sach_cu[1]} "
                    f"(tồn {sach_cu[2]})."
                )

                so_luong = input("Số lượng nhập thêm: ")

                try:
                    ton_moi, la_sach_moi = import_book(
                        kho_sach, ma, so_luong
                    )

                    print(f"Đã cộng thêm sách. Tồn mới: {ton_moi}.")

                except ValueError as loi:
                    print(f"Lỗi: {loi}")

            else:
                ten = input("Tên sách: ")
                gia = input("Giá bán (đồng): ")
                so_luong = input("Số lượng nhập: ")

                try:
                    ton_moi, la_sach_moi = import_book(
                        kho_sach, ma, so_luong, ten, gia
                    )

                    print(
                        f"Đã thêm sách mới {ma}. "
                        f"Kho có {len(kho_sach)} đầu sách."
                    )

                except ValueError as loi:
                    print(f"Lỗi: {loi}")

      
        elif lua_chon == "3":
            ma = input("Mã sách: ")
            so_luong = input("Số lượng bán: ")

            try:
                ton_con_lai = sell_book(
                    kho_sach, ma, so_luong
                )

                print(f"Bán sách thành công. Còn {ton_con_lai} cuốn.")

            except ValueError as loi:
                print(f"Lỗi: {loi}")

       
        elif lua_chon == "4":
            top_3 = get_top_books(kho_sach)

            print("Top 3 sách tồn nhiều nhất:")

            for i, sach in enumerate(top_3, start=1):
                print(
                    f"{i}. {sach[0]} | {sach[1]} | "
                    f"tồn {sach[2]} | {format_money(sach[3])}đ"
                )

    
        elif lua_chon == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
