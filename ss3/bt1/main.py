
from ss3.bt1.don_hang import (
    make_orders,
    format_money,
    get_orders_info,
    add_order,
    search_order,
    count_by_district
)


def show_menu():
    print("\n===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def main():
    danh_sach = make_orders()

    while True:
        show_menu()

        lua_chon = input("Chọn chức năng (1-5): ").strip()
        
        if lua_chon not in ["1", "2", "3", "4", "5"]:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if lua_chon == "1":
            ket_qua, tong_tien = get_orders_info(danh_sach)
            for dong in ket_qua:
                print(dong)
            print(
                f"Tổng: {len(danh_sach)} đơn, "
                f"thu hộ {format_money(tong_tien)}đ"
            )
        elif lua_chon == "2":
            ma = input("Nhập mã đơn: ")
            nguoi_nhan = input("Nhập người nhận: ")
            quan = input("Nhập quận: ")
            tien = input("Nhập tiền thu hộ: ")

            try:
                so_don = add_order(danh_sach, ma, nguoi_nhan, quan, tien)
                ma = ma.strip().upper()
                print(
                    f"Đã thêm đơn {ma} "
                    f"Hiện có {so_don} đơn"
                )

            except ValueError as loi:
                print(f"Lỗi: {loi}")

      
        elif lua_chon == "3":
            ma = input("Nhập mã đơn: ")

            don, so_lan = search_order(danh_sach, ma)

            if don is not None:
                print(
                    f"Tìm thấy: {don[0]} | {don[1]} | "
                    f"{don[2]} | {format_money(don[3])}đ "
                    f"(đã so sánh {so_lan} mã)."
                )
            else:
                ma = ma.strip().upper()

                print(
                    f"Không tìm thấy đơn {ma} "
                    f"(đã so sánh {so_lan} mã)."
                )

       
        elif lua_chon == "4":
            ten_quan = input("Nhập tên quận: ")

            so_don = count_by_district(danh_sach, ten_quan)

            print(f"Quận {ten_quan.strip()} có {so_don} đơn.")

     
        elif lua_chon == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
