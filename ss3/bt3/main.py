
from check_in import (
    make_passengers,
    check_in,
    search_sequential,
    search_early_stop,
    baggage_statistics
)



def show_menu():
    print("\n===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")



def show_passenger(khach, vi_tri):
    print(
        f"{vi_tri}. {khach[0]} | {khach[1]} | {khach[2]} kg"
    )



def view_passengers(danh_sach):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")

    lua_chon = input("Chọn cách xem: ").strip()

    if lua_chon not in ["1", "2", "3"]:
        print("Lựa chọn không hợp lệ.")
        return

    if lua_chon == "1":
        danh_sach_hien_thi = danh_sach
    else:
        k = input("Số hành khách: ").strip()

        if not k.isdigit() or int(k) <= 0:
            print("Lỗi: Số hành khách phải là số nguyên dương")
            return

        k = int(k)

        if lua_chon == "2":
            danh_sach_hien_thi = danh_sach[:k]
        else:
            danh_sach_hien_thi = danh_sach[-k:]

    for i, khach in enumerate(danh_sach_hien_thi, start=1):
        show_passenger(khach, i)

    if lua_chon == "1":
        print(f"Tổng: {len(danh_sach)} hành khách")



def add_passenger(danh_sach):
    ma = input("Mã đặt chỗ: ")
    ho_ten = input("Họ tên: ")
    hanh_ly = input("Hành lý ký gửi (kg): ")

    try:
        vi_tri, tong_khach = check_in(
            danh_sach, ma, ho_ten, hanh_ly
        )

        ma = ma.strip().upper()

        print(
            f"Đã check-in {ma} ở vị trí "
            f"{vi_tri}/{tong_khach}."
        )

    except ValueError as loi:
        print(f"Lỗi: {loi}")



def search_passenger(danh_sach):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")

    lua_chon = input("Chọn cách tìm: ").strip()

    if lua_chon not in ["1", "2"]:
        print("Lựa chọn không hợp lệ.")
        return

    ma = input("Mã đặt chỗ: ").strip().upper()

    if lua_chon == "1":
        khach, so_lan = search_sequential(danh_sach, ma)
        ten_cach_tim = "Tìm tuần tự"
    else:
        khach, so_lan = search_early_stop(danh_sach, ma)
        ten_cach_tim = "Tìm có dừng sớm"

    if khach is not None:
        print(
            f"{ten_cach_tim}: {khach[0]} | {khach[1]} | "
            f"{khach[2]} kg (so sánh {so_lan} mã)."
        )
    else:
        print(
            f"{ten_cach_tim}: không có {ma} "
            f"(so sánh {so_lan} mã)."
        )



def show_baggage_statistics(danh_sach):
    tong_kg, so_khach = baggage_statistics(danh_sach)

    print(f"Tổng hành lý: {tong_kg} kg")
    print(f"Số hành khách vượt 20 kg: {so_khach}")



def main():
    danh_sach = make_passengers()

    while True:
        show_menu()

        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon not in ["1", "2", "3", "4", "5"]:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )
            continue

        if lua_chon == "1":
            view_passengers(danh_sach)

        elif lua_chon == "2":
            add_passenger(danh_sach)

        elif lua_chon == "3":
            search_passenger(danh_sach)

        elif lua_chon == "4":
            show_baggage_statistics(danh_sach)

        elif lua_chon == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break


if __name__ == "__main__":
    main()
