from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from hw_17.pages.base_page import BasePage
from hw_17.pages.checkout_step_one_page import CheckoutStepOnePage


class CartPage(BasePage):

    CART_ITEM = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    CHECKOUT_BUTTON = (By.XPATH, '//*[@id="checkout"]')

    def wait_to_be_displayed(self):
        self.wait.until(EC.url_contains("/cart.html"))
        return self

    def get_products(self):
        items = self.driver.find_elements(*self.CART_ITEM)
        products = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            products.append(name)
        return products

    def get_price(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEM)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                price = item.find_element(*self.ITEM_PRICE).text
                return price
        raise ValueError("Product not found")

    def click_checkout_button(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutStepOnePage(self.driver)