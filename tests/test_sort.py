import pytest


@pytest.mark.parametrize(
    "value, reverse",
    [("az", False), ("za", True)],
    ids=["ten_A_Z", "ten_Z_A"],
)
def test_sort_by_name(inventory, value, reverse):
    """TC_SORT_01 – 02: Sắp xếp sản phẩm theo tên."""
    inventory.sort_by(value)
    names = inventory.item_names()
    assert names == sorted(names, reverse=reverse)


@pytest.mark.parametrize(
    "value, reverse",
    [("lohi", False), ("hilo", True)],
    ids=["gia_thap_den_cao", "gia_cao_den_thap"],
)
def test_sort_by_price(inventory, value, reverse):
    """TC_SORT_03 – 04: Sắp xếp sản phẩm theo giá."""
    inventory.sort_by(value)
    prices = inventory.item_prices()
    assert prices == sorted(prices, reverse=reverse)
