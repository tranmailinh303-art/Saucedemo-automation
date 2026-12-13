import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def go_to_checkout(inventory, slugs):
    for slug in slugs:
        inventory.add_to_cart(slug)
    inventory.open_cart()
    CartPage(inventory.driver).checkout()
    return CheckoutPage(inventory.driver)


@pytest.mark.smoke
def test_checkout_success(inventory):
    """TC_CHECKOUT_01: Đặt hàng thành công từ đầu đến cuối."""
    checkout = go_to_checkout(inventory, ["sauce-labs-backpack"])
    checkout.fill_information("Linh", "Tran", "100000")
    checkout.finish()
    assert checkout.complete_message() == "Thank you for your order!"


def test_checkout_subtotal(inventory):
    """TC_CHECKOUT_02: Tổng tiền hàng (Item total) bằng tổng giá các sản phẩm."""
    checkout = go_to_checkout(inventory, ["sauce-labs-backpack", "sauce-labs-bike-light"])
    checkout.fill_information("Linh", "Tran", "100000")
    assert checkout.subtotal() == pytest.approx(sum(checkout.item_prices()))


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "Tran", "100000", "Error: First Name is required"),
        ("Linh", "", "100000", "Error: Last Name is required"),
        ("Linh", "Tran", "", "Error: Postal Code is required"),
    ],
    ids=["thieu_first_name", "thieu_last_name", "thieu_postal_code"],
)
def test_checkout_missing_information(inventory, first, last, postal, expected_error):
    """TC_CHECKOUT_03 – 05: Bỏ trống thông tin bắt buộc thì hiện lỗi."""
    checkout = go_to_checkout(inventory, ["sauce-labs-backpack"])
    checkout.fill_information(first, last, postal)
    assert checkout.error_text() == expected_error
