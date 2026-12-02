

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]



def make_orders():
    return [don.copy() for don in SAMPLE_ORDERS]

def format_money(tien):
    return f"{tien:,}".replace(",", ".")

def get_orders_info(danh_sach):
    ket_qua = []
    tong_tien = 0

    for i, don in enumerate(danh_sach, start=1):
        ma, nguoi_nhan, quan, tien = don

        dong = (
            f"{i}. {ma} | {nguoi_nhan} | "
            f"{quan} | {format_money(tien)}đ"
        )

        ket_qua.append(dong)
        tong_tien += tien

    return ket_qua, tong_tien



def add_order(danh_sach, ma, nguoi_nhan, quan, tien):
    # Chuẩn hóa dữ liệu
    ma = str(ma).strip().upper()
    nguoi_nhan = str(nguoi_nhan).strip()
    quan = str(quan).strip()

    if ma == "":
        raise ValueError("Mã đơn không được để trống.")

    for don in danh_sach:
        if don[0].strip().upper() == ma:
            raise ValueError("Mã đơn đã tồn tại.")


    if nguoi_nhan == "":
        raise ValueError("Người nhận không được để trống.")


    if quan == "":
        raise ValueError("Quận không được để trống.")


    tien = str(tien).strip()

    if not tien.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    tien = int(tien)

    danh_sach.append([ma, nguoi_nhan, quan, tien])

    return len(danh_sach)


def search_order(danh_sach, ma_can_tim):
    ma_can_tim = str(ma_can_tim).strip().upper()

    so_lan_so_sanh = 0

    for don in danh_sach:
        so_lan_so_sanh += 1

        if don[0].strip().upper() == ma_can_tim:
            return don, so_lan_so_sanh

    return None, so_lan_so_sanh



def count_by_district(danh_sach, ten_quan):
    ten_quan = str(ten_quan).strip().lower()

    so_don = 0

    for don in danh_sach:
        if don[2].strip().lower() == ten_quan:
            so_don += 1

    return so_don
