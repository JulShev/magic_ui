from selenium import webdriver
import pytest
from time import sleep
from pages.cart_page import CartPage
from pages.category_page import CategoryPage
from pages.product_page import ProductPage


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    sleep(3)
    return  chrome_driver

@pytest.fixture
def cart_page(driver):
    return CartPage(driver)

@pytest.fixture
def category_page(driver):
    return CategoryPage(driver)

@pytest.fixture
def product_page(driver):
    return ProductPage(driver)
