from selenium.webdriver.common.by import By

from hw_17.pages.base_page import BasePage
from hw_17.pages.cart_page import CartPage
from hw_17.pages.item_page import ItemPage


class ProductsPage(BasePage):
    PRODUCTS = (By.CSS_SELECTOR, '.inventory_item')
    PRODUCTS_NAME = (By.CSS_SELECTOR, '.inventory_item_name')
    ADD_TO_CARD = (By.CSS_SELECTOR, "button")
    CARD = (By.CLASS_NAME, "shopping_cart_link")
    HEADER_LABEL = (By.CSS_SELECTOR, ".header_label")

    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCTS_NAME).text
            if name == product_name:
                product.find_element(*self.ADD_TO_CARD).click()
                return self
        raise ValueError("Product not found")

    def open_item_feature(self, item_name):
        items = self.driver.find_elements(*self.PRODUCTS)
        for item in items:
            name = item.find_element(*self.PRODUCTS_NAME).text
            if name == item_name:
                item.find_element(*self.PRODUCTS_NAME).click()
                return ItemPage(self.driver)
        raise ValueError("Item not found")

    def click_cart_button(self):
        self.click(self.CARD)
        return CartPage(self.driver)

    def wait_loaded_page_products(self):
        self.is_loaded(self.HEADER_LABEL)
        return self

    def get_header_product_page(self):
        return self.get_text(self.HEADER_LABEL)
