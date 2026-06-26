import pytest


@pytest.mark.smoke
def test_empty_cart_text(cart_page):
    cart_page.open_page()
    cart_page.check_empty_cart_text("Your cart is empty!")

@pytest.mark.smoke
def test_cart_url_is_correct(cart_page):
        cart_page.open_page()
        cart_page.check_url_is_correct()

@pytest.mark.smoke
def test_login_button_is_visible(cart_page):
    cart_page.open_page()
    cart_page.check_login_button_is_displayed()
