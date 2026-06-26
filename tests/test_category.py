import pytest


@pytest.mark.smoke
def test_category_title_is_displayed(category_page):
    category_page.open_page()
    title_text = category_page.get_title_text()
    assert "Desks" in title_text

@pytest.mark.smoke
def test_search_icon_is_displayed(category_page):
    category_page.open_page()
    category_page.check_search_icon_is_displayed()

@pytest.mark.smoke
def test_cart_icon_is_displayed_on_hover(category_page):
    category_page.open_page()
    category_page.check_cart_icon_is_displayed_on_hover()
