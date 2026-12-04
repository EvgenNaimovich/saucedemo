import pytest

from hw_17.pages.login_page import LoginPage

@pytest.mark.advanced
@pytest.mark.negative
@pytest.mark.parametrize(
    "login, password, expected",
    [
        (
            "standard_user",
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
            "secret_sauce",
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
