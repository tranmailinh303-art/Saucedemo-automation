# Test case – SauceDemo

Trang kiểm thử: https://www.saucedemo.com/ · Mật khẩu chung: `secret_sauce`

| ID | Chức năng | Mô tả | Dữ liệu | Kết quả mong đợi | File test |
|---|---|---|---|---|---|
| TC_LOGIN_01 | Đăng nhập | Đăng nhập với tài khoản hợp lệ | standard_user / secret_sauce | Chuyển sang trang Products | test_login.py |
| TC_LOGIN_02 | Đăng nhập | Sai mật khẩu | standard_user / wrong_password | Báo lỗi username và password không khớp | test_login.py |
| TC_LOGIN_03 | Đăng nhập | Tài khoản bị khóa | locked_out_user / secret_sauce | Báo lỗi tài khoản đã bị khóa | test_login.py |
| TC_LOGIN_04 | Đăng nhập | Bỏ trống username | (trống) / secret_sauce | Báo lỗi Username is required | test_login.py |
| TC_LOGIN_05 | Đăng nhập | Bỏ trống password | standard_user / (trống) | Báo lỗi Password is required | test_login.py |
| TC_CART_01 | Giỏ hàng | Thêm 1 sản phẩm | Sauce Labs Backpack | Biểu tượng giỏ hàng hiện số 1 | test_cart.py |
| TC_CART_02 | Giỏ hàng | Thêm 3 sản phẩm | Backpack, Bike Light, Bolt T-Shirt | Giỏ hàng có đúng 3 sản phẩm | test_cart.py |
| TC_CART_03 | Giỏ hàng | Xóa sản phẩm vừa thêm | Sauce Labs Backpack | Biểu tượng giỏ hàng không còn số | test_cart.py |
| TC_SORT_01 | Sắp xếp | Theo tên A–Z | az | Tên sản phẩm theo thứ tự A–Z | test_sort.py |
| TC_SORT_02 | Sắp xếp | Theo tên Z–A | za | Tên sản phẩm theo thứ tự Z–A | test_sort.py |
| TC_SORT_03 | Sắp xếp | Giá thấp đến cao | lohi | Giá tăng dần | test_sort.py |
| TC_SORT_04 | Sắp xếp | Giá cao đến thấp | hilo | Giá giảm dần | test_sort.py |
| TC_CHECKOUT_01 | Thanh toán | Đặt hàng thành công | Linh / Tran / 100000 | Hiện "Thank you for your order!" | test_checkout.py |
| TC_CHECKOUT_02 | Thanh toán | Kiểm tra tổng tiền hàng | Backpack + Bike Light | Item total bằng tổng giá 2 sản phẩm | test_checkout.py |
| TC_CHECKOUT_03 | Thanh toán | Bỏ trống First Name | (trống) / Tran / 100000 | Báo lỗi First Name is required | test_checkout.py |
| TC_CHECKOUT_04 | Thanh toán | Bỏ trống Last Name | Linh / (trống) / 100000 | Báo lỗi Last Name is required | test_checkout.py |
| TC_CHECKOUT_05 | Thanh toán | Bỏ trống Postal Code | Linh / Tran / (trống) | Báo lỗi Postal Code is required | test_checkout.py |
