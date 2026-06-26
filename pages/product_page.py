from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'

    product_title_loc = (
        By.TAG_NAME, "h1")
    add_to_cart_button_loc = (
        By.ID, "add_to_cart")

    def check_product_title_is(self, text):
        product_title = self.find(self.product_title_loc)
        assert product_title.text == text

    def check_product_title_font(self):
        product_title = self.find(self.product_title_loc)
        font = product_title.value_of_css_property("font-family")
        assert "Inter" in font

    def check_add_to_cart_button_is_displayed(self):
        button = self.find(self.add_to_cart_button_loc)
        assert button.is_displayed()
