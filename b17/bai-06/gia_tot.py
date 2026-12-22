import sys


def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy k lượt Selection sort (không cần xếp hết list): sau k lượt, k giá thấp nhất ở đầu.
    if k <= 0:
        return []

    ket_qua = prices[:]
    so_luot = min(k, len(ket_qua))
    for i in range(so_luot):
        min_index = i
        for j in range(i + 1, len(ket_qua)):
            if ket_qua[j] < ket_qua[min_index]:
                min_index = j
        ket_qua[i], ket_qua[min_index] = ket_qua[min_index], ket_qua[i]
    return ket_qua[:so_luot]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
