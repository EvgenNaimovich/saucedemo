from selenium.webdriver.common.by import By

from hw_17.pages.base_page import BasePage
from hw_17.pages.products_page import ProductsPage


class LoginPage(BasePage):

    USERNAME = (By.CSS_SELECTOR, '#user-name')
    PASSWORD = (By.CSS_SELECTOR, '#password')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '#login-button')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def open_login_page(self):
        self.driver.get("https://www.saucedemo.com/")
        return self

    def login(self, username, password):
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

    def get_error_message(self,username, password):
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return self.get_text(self.ERROR_MESSAGE)
