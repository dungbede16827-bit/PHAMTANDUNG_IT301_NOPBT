
def loyal_customers(buyers, min_orders):
   
    danh_sach = []
    for ma in buyers:
        danh_sach.append(ma.strip().upper())

    
    ket_qua = []
    for ma in danh_sach:
        if danh_sach.count(ma) >= min_orders:
            if ma not in ket_qua:
                ket_qua.append(ma)

    
    ket_qua.sort()
    return ket_qua


def loyal_customers_fast(buyers, min_orders):
    
    danh_sach = []
    for ma in buyers:
        danh_sach.append(ma.strip().upper())

   
    danh_sach.sort()

    ket_qua = []
    i = 0

    
    while i < len(danh_sach):
        ma = danh_sach[i]
        dem = 0

        while i < len(danh_sach) and danh_sach[i] == ma:
            dem += 1
            i += 1

        if dem >= min_orders:
            ket_qua.append(ma)

    return ket_qua
