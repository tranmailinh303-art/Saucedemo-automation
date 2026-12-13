from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ITEM_PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    COMPLETE_HEADER = (By.CSS_SELECTOR, ".complete-header")

    def fill_information(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def error_text(self):
        return self.text_of(self.ERROR_MESSAGE)

    def item_prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICES)]

    def subtotal(self):
        # Ví dụ chữ trên trang: "Item total: $39.98"
        return float(self.text_of(self.SUBTOTAL).split("$")[1])

    def finish(self):
        self.click(self.FINISH_BUTTON)

    def complete_message(self):
        return self.text_of(self.COMPLETE_HEADER)
