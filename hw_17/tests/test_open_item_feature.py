import pytest

from config.settings import SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD
from hw_17.pages.login_page import LoginPage

@pytest.mark.advanced
@pytest.mark.positive
@pytest.mark.parametrize(
    "item_name, expected",
    [
        ("Sauce Labs Onesie", "Sauce Labs Onesie"),
        ("Sauce Labs Fleece Jacket", "Sauce Labs Fleece Jacket"),
    ]
)
def test_open_item_feature(driver, item_name, expected):
    login_page = LoginPage(driver)
    product_name = (
        login_page
        .open_login_page()
        .login(SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD)
        .open_item_feature(item_name)
    ).wait_loaded_item_page()

    assert product_name.get_item_name() == expected
