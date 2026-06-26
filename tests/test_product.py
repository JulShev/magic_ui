import pytest


@pytest.mark.smoke
def test_product_title(product_page):
    product_page.open_page()
    product_page.check_product_title_is("Office Design Software")

@pytest.mark.smoke
def test_product_title_font(product_page):
    product_page.open_page()
    product_page.check_product_title_font()

@pytest.mark.smoke
def test_add_to_cart_button_is_displayed(product_page):
    product_page.open_page()
    product_page.check_add_to_cart_button_is_displayed()
