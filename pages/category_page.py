from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains


class CategoryPage(BasePage):
    page_url = '/shop/category/desks-1'

    title_loc = (By.CLASS_NAME, "d-inline-block")
    search_icon_loc = (By.CSS_SELECTOR, ".oi.oi-search")
    product_loc = (
        By.CSS_SELECTOR,
        ".oe_product_cart")
    cart_icon_loc = (
        By.CSS_SELECTOR,
        "a.a-submit[aria-label='Shopping cart']")


    def check_category_title_is_displayed(self):
        title = self.find(self.title_loc).text
        assert "Desks" in title

    def check_search_icon_is_displayed(self):
        search_icon = self.find(self.search_icon_loc)
        assert search_icon.is_displayed()

    def check_cart_icon_is_displayed_on_hover(self):
        product = self.find(self.product_loc)
        ActionChains(self.driver).move_to_element(product).perform()
        cart_icon = self.find(self.cart_icon_loc)
        assert cart_icon.is_displayed()
