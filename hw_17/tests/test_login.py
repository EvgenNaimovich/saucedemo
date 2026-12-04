import pytest

from config.settings import SAUSEDEMO_PASSWORD, SAUSEDEMO_USERNAME
from hw_17.pages.login_page import LoginPage


@pytest.mark.advanced
@pytest.mark.positive
def test_login(driver):
    login_page = LoginPage(driver)
    products_page = (
        login_page
        .open_login_page()
        .login(SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD)
    )

    products_page.wait_loaded_page_products()

    assert products_page.get_header_product_page() == "Swag Labs"


@pytest.mark.advanced
@pytest.mark.negative
@pytest.mark.parametrize(
    "login, password, expected",
    [
        (
                SAUSEDEMO_USERNAME,
                "asdf",
                "Epic sadface: Username and password do not match any user in this service"
        ),
        (
                "asdfasdf",
                "asdf",
                "Epic sadface: Username and password do not match any user in this service"
        ),
        (
                "sdasd1",
                SAUSEDEMO_PASSWORD,
                "Epic sadface: Username and password do not match any user in this service"
        ),
    ]
)
def test_login_fail(driver, login, password, expected):
    login_page = LoginPage(driver)

    error_message = (
        login_page
        .open_login_page()
        .get_error_message(login, password)
    )

    assert error_message == expected
