from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from hw_17.pages.base_page import BasePage
from hw_17.pages.checkout_step_two_page import CheckoutStepTwoPage


class CheckoutStepOnePage(BasePage):

    FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE_BUTTON = (By.CSS_SELECTOR, '[data-test="continue"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')
    PAGE_TITLE = (By.CSS_SELECTOR, '.title')

    def wait_loaded_checkout_one_page(self):
        self.wait.until(
            EC.url_contains("/checkout-step-one.html")
        )
        self.is_loaded(self.PAGE_TITLE)
        return self

    def fill_checkout_form(self, first_name, last_name, postal_code):
        self.input_text(self.FIRST_NAME, first_name)
        self.input_text(self.LAST_NAME, last_name)
        self.input_text(self.POSTAL_CODE, postal_code)
        return self

    def click_continue_button(self):
        self.click(self.CONTINUE_BUTTON)
        return CheckoutStepTwoPage(self.driver)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)