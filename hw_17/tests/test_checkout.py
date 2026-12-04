import pytest
import allure

from config.settings import SAUSEDEMO_USERNAME, SAUSEDEMO_PASSWORD
from hw_17.pages.login_page import LoginPage


@pytest.mark.advanced
@pytest.mark.positive
@pytest.mark.checkout
@allure.feature("Checkout")
@allure.story("Успешное оформление заказа")
@allure.title("Успешное заполнение формы Checkout")
def test_checkout_success(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    with allure.step("Авторизация и добавление товара в корзину"):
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

    with allure.step("Заполнение формы оформления заказа"):
        checkout_two_page = (
            checkout_page
            .fill_checkout_form("Evgen", "Naimovich", "38")
            .click_continue_button()
            .wait_loaded_checkout_two_page()
        )

    with allure.step("Проверка успешного перехода"):
        assert checkout_two_page.get_page_title() == "Checkout: Overview"


@pytest.mark.advanced
@pytest.mark.checkout
@pytest.mark.negative
@allure.feature("Checkout")
@allure.story("Проверка обязательных полей")
@allure.title("Ошибка при отправке пустой формы")
def test_checkout_empty_fields(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    with allure.step("Авторизация и переход к Checkout"):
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

    with allure.step("Отправка пустой формы"):
        checkout_page.click_continue_button()

    with allure.step("Проверка сообщения об ошибке"):
        assert checkout_page.get_error_message() == (
            "Error: First Name is required"
        )


@pytest.mark.advanced
@pytest.mark.checkout
@pytest.mark.negative
@allure.feature("Checkout")
@allure.story("Проверка обязательных полей")
@allure.title("Ошибка при отсутствии Postal Code")
def test_checkout_without_postal_code(driver):

    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    with allure.step("Авторизация и переход к Checkout"):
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

    with allure.step("Заполнение формы без Postal Code"):
        checkout_page.fill_checkout_form("Evgen", "Naimovich", "")

    with allure.step("Проверка сообщения об ошибке"):
        checkout_page.click_continue_button()

        assert checkout_page.get_error_message() == (
            "Error: Postal Code is required"
        )
