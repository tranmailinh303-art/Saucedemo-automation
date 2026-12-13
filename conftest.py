import os

import pytest
from selenium import webdriver

from config import BASE_URL, PASSWORD


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        help="Chạy Chrome ở chế độ ẩn, không mở cửa sổ trình duyệt",
    )


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    # Tắt hộp thoại lưu mật khẩu / cảnh báo mật khẩu bị lộ của Chrome,
    # vì nó che mất trang và làm test bị lỗi.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--window-size=1366,768")
    # Chế độ ẩn danh: không lưu mật khẩu, không hiện cảnh báo mật khẩu bị lộ.
    options.add_argument("--incognito")
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")

    # Selenium 4.6+ tự tải ChromeDriver phù hợp, không cần cài riêng.
    drv = webdriver.Chrome(options=options)
    drv.get(BASE_URL)
    yield drv
    drv.quit()


@pytest.fixture
def inventory(driver):
    """Đăng nhập bằng tài khoản chuẩn và trả về trang danh sách sản phẩm."""
    from pages.inventory_page import InventoryPage
    from pages.login_page import LoginPage

    LoginPage(driver).login("standard_user", PASSWORD)
    return InventoryPage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Chụp màn hình khi một test bị fail, lưu vào thư mục screenshots/."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            os.makedirs("screenshots", exist_ok=True)
            drv.save_screenshot(os.path.join("screenshots", f"{item.name}.png"))
