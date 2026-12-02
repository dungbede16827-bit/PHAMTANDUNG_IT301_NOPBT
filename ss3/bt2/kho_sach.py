
SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [sach.copy() for sach in SAMPLE_BOOKS]


def format_money(tien):
    return f"{tien:,}".replace(",", ".")



def check_positive_number(gia_tri, ten_loi):
    gia_tri = str(gia_tri).strip()

    if not gia_tri.isdigit() or int(gia_tri) <= 0:
        raise ValueError(ten_loi)

    return int(gia_tri)



def get_stock_info(kho_sach):
    ket_qua = []
    tong_cuon = 0
    tong_gia_tri = 0

    for i, sach in enumerate(kho_sach, start=1):
        ma, ten, ton, gia = sach

        ket_qua.append(
            f"{i}. {ma} | {ten} | tồn {ton} | {format_money(gia)}đ"
        )

        tong_cuon += ton
        tong_gia_tri += ton * gia

    return ket_qua, len(kho_sach), tong_cuon, tong_gia_tri



def add_book(kho_sach, ma, ten, gia, so_luong):
    ma = str(ma).strip().upper()
    ten = str(ten).strip()

    if ma == "":
        raise ValueError("Mã sách không được để trống")

    for sach in kho_sach:
        if sach[0].strip().upper() == ma:
            raise ValueError("Mã sách đã tồn tại")

    if ten == "":
        raise ValueError("Tên sách không được để trống")

    gia = check_positive_number(gia, "Giá bán phải là số nguyên dương")
    so_luong = check_positive_number(so_luong, "Số lượng phải là số nguyên dương")

    kho_sach.append([ma, ten, so_luong, gia])

    return len(kho_sach)



def import_book(kho_sach, ma, so_luong, ten=None, gia=None):
    ma = str(ma).strip().upper()

    if ma == "":
        raise ValueError("Mã sách không được để trống")

    so_luong = check_positive_number(
        so_luong, "Số lượng phải là số nguyên dương"
    )

    
    for sach in kho_sach:
        if sach[0].strip().upper() == ma:
            sach[2] += so_luong
            return sach[2], False

    
    add_book(kho_sach, ma, ten, gia, so_luong)

    return so_luong, True



def sell_book(kho_sach, ma, so_luong):
    ma = str(ma).strip().upper()

  
    so_luong = check_positive_number(
        so_luong, "Số lượng phải là số nguyên dương"
    )


    for sach in kho_sach:
        if sach[0].strip().upper() == ma:
            if so_luong > sach[2]:
                raise ValueError(
                    f"Không đủ sách: còn {sach[2]} cuốn"
                )

            sach[2] -= so_luong

            return sach[2]

    raise ValueError(f"Mã sách {ma} không có trong kho")



def get_top_books(kho_sach):
    
    danh_sach_phu = sorted(
        kho_sach,
        key=lambda sach: sach[2],
        reverse=True
    )

    return danh_sach_phu[:3]
