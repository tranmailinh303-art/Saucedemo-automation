import pytest

from config import PASSWORD
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_success(driver):
    """TC_LOGIN_01: Đăng nhập thành công với tài khoản hợp lệ."""
    LoginPage(driver).login("standard_user", PASSWORD)
    assert "inventory.html" in driver.current_url
    assert InventoryPage(driver).title() == "Products"


@pytest.mark.parametrize(
    "case_id, username, password, expected_error",
    [
        ("TC_LOGIN_02", "standard_user", "wrong_password",
         "Epic sadface: Username and password do not match any user in this service"),
        ("TC_LOGIN_03", "locked_out_user", PASSWORD,
         "Epic sadface: Sorry, this user has been locked out."),
        ("TC_LOGIN_04", "", PASSWORD,
         "Epic sadface: Username is required"),
        ("TC_LOGIN_05", "standard_user", "",
         "Epic sadface: Password is required"),
    ],
    ids=["sai_mat_khau", "tai_khoan_bi_khoa", "bo_trong_username", "bo_trong_password"],
)
def test_login_failed(driver, case_id, username, password, expected_error):
    """TC_LOGIN_02 – 05: Đăng nhập thất bại hiển thị đúng thông báo lỗi."""
    page = LoginPage(driver)
    page.login(username, password)
    assert page.error_text() == expected_error
    assert "inventory.html" not in driver.current_url
