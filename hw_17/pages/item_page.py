from selenium.webdriver.common.by import By

from hw_17.pages.base_page import BasePage


class ItemPage(BasePage):

    ITEM_NAME = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')

    def wait_loaded_item_page(self):
        self.is_loaded(self.ITEM_NAME)
        return self

    def get_item_name(self):
        return self.get_text(self.ITEM_NAME)
