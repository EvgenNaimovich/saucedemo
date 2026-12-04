from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from hw_17.pages.base_page import BasePage
from hw_17.pages.checkout_complete import CheckoutComplete


class CheckoutStepTwoPage(BasePage):

    PAGE_TITLE = (By.CSS_SELECTOR, '.title')
    FINISH_BUTTON = (By.CSS_SELECTOR, '[data-test="finish"]')

    def wait_loaded_checkout_two_page(self):
        self.wait.until(
            EC.url_contains("/checkout-step-two.html")
        )
        self.is_loaded(self.PAGE_TITLE)
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def click_finish_button(self):
        self.click(self.FINISH_BUTTON)
        return CheckoutComplete(self.driver)