
from giam_gia import (
    discounted_price,
    apply_discount_in_place,
    discounted_copy,
    total_after_discount
)


def kiem_tra():
    
    assert discounted_price(259000, 15) == 220000
    assert discounted_price(99000, 15) == 84000
    assert discounted_price(1500, 15) == 1000

    
    for percent in [0, 91, 95, -5]:
        try:
            discounted_price(259000, percent)
            assert False
        except ValueError as error:
            assert str(error) == "Phần trăm giảm phải từ 1 đến 90."

    
    prices = [259000, 99000, 1490000, 1500]
    gia_goc = prices.copy()

    result = discounted_copy(prices, 15)

    assert result == [220000, 84000, 1266000, 1000]
    assert prices == gia_goc
    assert result is not prices

    
    prices = [259000, 99000, 1490000, 1500]

    ket_qua = apply_discount_in_place(prices, 15)

    assert ket_qua is None
    assert prices == [220000, 84000, 1266000, 1000]

    
    prices = [259000, 99000, 1490000]
    gia_goc = prices.copy()

    try:
        apply_discount_in_place(prices, 95)
        assert False
    except ValueError:
        assert prices == gia_goc

    
    prices = [259000, 99000, 1490000, 1500]

    assert total_after_discount(prices, 15) == 1571000
    assert discounted_copy([], 15) == []
    assert total_after_discount([], 15) == 0

    empty_prices = []
    assert apply_discount_in_place(empty_prices, 15) is None
    assert empty_prices == []

    print("Đã vượt qua cả 5 mục kiểm tra!")


if __name__ == "__main__":
    kiem_tra()
