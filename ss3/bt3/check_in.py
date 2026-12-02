

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Hoàng Đức Huy", 28],
    ["QT609", "Nguyễn Thu Quỳnh", 12],
]



def make_passengers():
    return [khach.copy() for khach in SAMPLE_PASSENGERS]



def validate_booking_code(ma):
    ma = str(ma).strip().upper()

   
    if len(ma) != 5:
        return False

    if not (ma[0:2].isalpha() and ma[0:2].isascii()):
        return False

  
    if not ma[2:5].isdigit() or not ma[2:5].isascii():
        return False

    return True



def check_in(danh_sach, ma, ho_ten, hanh_ly):
    ma = str(ma).strip().upper()
    ho_ten = str(ho_ten).strip()

    if not validate_booking_code(ma):
        raise ValueError(
            "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số"
        )


    for khach in danh_sach:
        if khach[0] == ma:
            raise ValueError("Mã đặt chỗ đã tồn tại")

    
    if ho_ten == "":
        raise ValueError("Họ tên không được để trống")
                        
   
    hanh_ly = str(hanh_ly).strip()

    if not hanh_ly.isdigit():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")

    hanh_ly = int(hanh_ly)

    if hanh_ly < 0 or hanh_ly > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")

    
    vi_tri = 0

    while vi_tri < len(danh_sach):
        if danh_sach[vi_tri][0] > ma:
            break

        vi_tri += 1

  
    danh_sach.insert(vi_tri, [ma, ho_ten, hanh_ly])

    return vi_tri + 1, len(danh_sach)


def search_sequential(danh_sach, ma):
    ma = str(ma).strip().upper()
    so_lan_so_sanh = 0

    for khach in danh_sach:
        so_lan_so_sanh += 1

        if khach[0] == ma:
            return khach, so_lan_so_sanh

    return None, so_lan_so_sanh



def search_early_stop(danh_sach, ma):
    ma = str(ma).strip().upper()
    so_lan_so_sanh = 0

    for khach in danh_sach:
        so_lan_so_sanh += 1

        if khach[0] == ma:
            return khach, so_lan_so_sanh

        if khach[0] > ma:
            return None, so_lan_so_sanh

    return None, so_lan_so_sanh



def baggage_statistics(danh_sach):
    tong_kg = 0
    so_khach_vuot_20kg = 0

    for khach in danh_sach:
        tong_kg += khach[2]

        if khach[2] > 20:
            so_khach_vuot_20kg += 1

    return tong_kg, so_khach_vuot_20kg
