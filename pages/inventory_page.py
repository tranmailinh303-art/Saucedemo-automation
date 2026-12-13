from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def title(self):
        return self.text_of(self.TITLE)

    def add_to_cart(self, product_slug):
        """product_slug ví dụ: 'sauce-labs-backpack'."""
        self.click((By.ID, f"add-to-cart-{product_slug}"))

    def remove_from_cart(self, product_slug):
        self.click((By.ID, f"remove-{product_slug}"))

    def cart_count(self):
        if not self.is_displayed(self.CART_BADGE):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def sort_by(self, value):
        """value: 'az', 'za', 'lohi' (giá thấp đến cao), 'hilo' (giá cao đến thấp)."""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(value)

    def item_names(self):
        return [e.text for e in self.find_all(self.ITEM_NAMES)]

    def item_prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICES)]

    def open_cart(self):
        self.click(self.CART_LINK)
