from selenium.webdriver.common.by import By

from hw_17.pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class CheckoutComplete(BasePage):

    PAGE_TITLE = (By.CSS_SELECTOR, '.title')

    def wait_loaded_checkout_complete_page(self):
        self.wait.until(
            EC.url_contains("/checkout-complete.html")
        )
        self.is_loaded(self.PAGE_TITLE)
        return self

    def get_title_checkout_complete_page(self):
        return self.get_text(self.PAGE_TITLE)