import pytest

from pages.cart_page import CartPage


@pytest.mark.smoke
def test_add_one_item(inventory):
    """TC_CART_01: Thêm 1 sản phẩm, số trên biểu tượng giỏ hàng là 1."""
    inventory.add_to_cart("sauce-labs-backpack")
    assert inventory.cart_count() == 1


def test_add_multiple_items(inventory):
    """TC_CART_02: Thêm 3 sản phẩm, giỏ hàng hiển thị đúng 3 sản phẩm."""
    for slug in ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-bolt-t-shirt"]:
        inventory.add_to_cart(slug)
    assert inventory.cart_count() == 3

    inventory.open_cart()
    names = CartPage(inventory.driver).item_names()
    assert names == [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
    ]


def test_remove_item(inventory):
    """TC_CART_03: Xóa sản phẩm vừa thêm, biểu tượng giỏ hàng không còn số."""
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.remove_from_cart("sauce-labs-backpack")
    assert inventory.cart_count() == 0
