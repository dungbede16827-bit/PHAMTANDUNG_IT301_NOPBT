
from than_thiet import loyal_customers, loyal_customers_fast


du_lieu = [
    (["KH01", "KH01"], 2),
    (["KH01", "KH01", "KH01"], 2),
    (["KH03", "kh03 ", "KH03"], 2),
    (["KH03", "KH02", "KH03", "KH02"], 2),
    ([" kh01", "KH01", "kh01 "], 3),
    (["KH01", "KH02", "KH01", "KH03"], 2)
]

for i in range(len(du_lieu)):
    buyers = du_lieu[i][0]
    min_orders = du_lieu[i][1]

    print("Bộ kiểm tra", i + 1)
    print("Kết quả count:", loyal_customers(buyers, min_orders))
    print("Kết quả nhanh:", loyal_customers_fast(buyers, min_orders))
    print("--------------------")


buyers_lon = []
for i in range(25000):
    ma = "KH" + str(i)
    buyers_lon.append(ma)
    buyers_lon.append(ma)

print("Số đơn hàng:", len(buyers_lon))
print("Số khách thân thiết:", len(loyal_customers_fast(buyers_lon, 2)))
