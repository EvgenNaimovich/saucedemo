import pytest

from hw_17.pages.login_page import LoginPage

@pytest.mark.advanced
@pytest.mark.positive
def test_login(driver):
    login_page = LoginPage(driver)
    products_page = (
        login_page
        .open_login_page()
        .login("standard_user", "secret_sauce")
    )

    products_page.wait_loaded_page_products()

    assert products_page.get_header_product_page() == "Swag Labs"
