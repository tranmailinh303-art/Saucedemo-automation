# SauceDemo Automation Test

Dự án tự học Automation Test: kiểm thử tự động website bán hàng mẫu [SauceDemo](https://www.saucedemo.com/) bằng **Python, Selenium WebDriver và pytest**, tổ chức theo mô hình **Page Object Model**.

## Phạm vi

17 test case tự động cho 4 chức năng:

| Chức năng | Số test | Nội dung |
|---|---|---|
| Đăng nhập | 5 | Đăng nhập đúng; sai mật khẩu; tài khoản bị khóa; bỏ trống trường bắt buộc |
| Giỏ hàng | 3 | Thêm 1 và nhiều sản phẩm; xóa sản phẩm |
| Sắp xếp | 4 | Theo tên A–Z, Z–A; theo giá tăng, giảm |
| Thanh toán | 5 | Đặt hàng thành công; kiểm tra tổng tiền; bỏ trống thông tin bắt buộc |

Chi tiết từng test case nằm trong [docs/test_cases.md](docs/test_cases.md).

## Kỹ thuật đã dùng

- **Page Object Model:** mỗi trang web là một class trong `pages/`, test chỉ gọi hàm, không chứa locator. Khi giao diện đổi, chỉ cần sửa một chỗ.
- **Explicit wait** (`WebDriverWait`) thay cho `time.sleep`, giúp test ổn định hơn.
- **Data-driven test** với `pytest.mark.parametrize`: một hàm test chạy với nhiều bộ dữ liệu.
- **Fixture** trong `conftest.py`: mở và đóng trình duyệt, đăng nhập sẵn cho các test cần.
- **Báo cáo HTML** bằng pytest-html, và **tự chụp màn hình** khi test fail.

## Cấu trúc

```
saucedemo-automation/
├── conftest.py          # fixture mở trình duyệt, đăng nhập, chụp màn hình khi fail
├── pytest.ini
├── requirements.txt
├── pages/               # Page Object
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   ├── test_sort.py
│   └── test_checkout.py
└── docs/test_cases.md
```

## Cách chạy

Yêu cầu: Python 3.9 trở lên và trình duyệt Chrome.

```bash
# 1. Tạo môi trường ảo và cài thư viện
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt

# 2. Chạy toàn bộ test (mở cửa sổ Chrome)
pytest

# 3. Chạy ẩn trình duyệt
pytest --headless

# 4. Chỉ chạy các test quan trọng
pytest -m smoke
```

Sau khi chạy, mở `reports/report.html` để xem báo cáo. Ảnh chụp các test fail nằm trong `screenshots/`.
