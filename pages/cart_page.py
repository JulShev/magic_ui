from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    page_url = '/shop/cart'

    empty_text_loc = (
        By.XPATH,
        "//div[contains(text(), 'Your cart is empty!')]"
    )
    login_button_loc = (
        By.CSS_SELECTOR,
        "a.btn.btn-outline-secondary[href='/web/login']"
    )

    def check_empty_cart_text(self, text):
        empty_cart_message = self.find(self.empty_text_loc)
        assert empty_cart_message.text.strip() == text

    def check_url_is_correct(self):
        assert "/shop/cart" in self.driver.current_url

    def check_login_button_is_displayed(self):
        login_button = self.find(self.login_button_loc)
        assert login_button.is_displayed()
