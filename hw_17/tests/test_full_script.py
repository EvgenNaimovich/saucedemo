import pytest

from config.settings import SAUSEDEMO_PASSWORD, SAUSEDEMO_USERNAME
from hw_17.pages.login_page import LoginPage


@pytest.mark.advanced
@pytest.mark.positive
@pytest.mark.checkout
def test_checkout_success(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    checkout_page = (
        login_page
        .open_login_page()
        .login(SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD)
        .add_to_cart(product_name)
        .click_cart_button()
        .wait_to_be_displayed()
        .click_checkout_button()
        .wait_loaded_checkout_one_page()
    )

    checkout_complete_page = (
        checkout_page
        .fill_checkout_form("Evgen", "Naimovich", "38")
        .click_continue_button()
        .wait_loaded_checkout_two_page()
        .click_finish_button()
        .wait_loaded_checkout_complete_page()
    )

    assert checkout_complete_page.get_title_checkout_complete_page() == "Checkout: Complete!"