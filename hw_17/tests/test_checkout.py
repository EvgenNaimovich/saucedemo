import pytest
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
        .login("standard_user", "secret_sauce")
        .add_to_cart(product_name)
        .click_cart_button()
        .wait_to_be_displayed()
        .click_checkout_button()
        .wait_loaded_checkout_one_page()
    )

    checkout_two_page = (
        checkout_page
        .fill_checkout_form("Evgen", "Naimovich", "38")
        .click_continue_button()
        .wait_loaded_checkout_two_page()
    )

    assert checkout_two_page.get_page_title() == "Checkout: Overview"


@pytest.mark.advanced
@pytest.mark.checkout
@pytest.mark.negative
def test_checkout_empty_fields(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    checkout_page = (
        login_page
        .open_login_page()
        .login("standard_user", "secret_sauce")
        .add_to_cart(product_name)
        .click_cart_button()
        .wait_to_be_displayed()
        .click_checkout_button()
        .wait_loaded_checkout_one_page()
    )

    checkout_page.click_continue_button()

    assert checkout_page.get_error_message() == (
        "Error: First Name is required"
    )


@pytest.mark.advanced
@pytest.mark.checkout
@pytest.mark.negative
def test_checkout_without_postal_code(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    checkout_page = (
        login_page
        .open_login_page()
        .login("standard_user", "secret_sauce")
        .add_to_cart(product_name)
        .click_cart_button()
        .wait_to_be_displayed()
        .click_checkout_button()
        .wait_loaded_checkout_one_page()
    )

    checkout_page.fill_checkout_form("Evgen", "Naimovich", "")
    checkout_page.click_continue_button()

    assert checkout_page.get_error_message() == (
        "Error: Postal Code is required"
    )