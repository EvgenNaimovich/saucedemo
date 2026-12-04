from config.settings import SAUSEDEMO_PASSWORD, SAUSEDEMO_USERNAME
from hw_17.pages.login_page import LoginPage


def test_pay_item(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    cart_page = (
        login_page
        .open_login_page()
        .login(SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD)
        .add_to_cart(product_name)
        .click_cart_button()
        .wait_to_be_displayed()

    )
    products = cart_page.get_products()

    assert product_name in products
    assert cart_page.get_price(product_name) == "$9.99"
