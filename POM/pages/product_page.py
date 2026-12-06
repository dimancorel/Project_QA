from pages.base_page import BasePage
from pages.locators import MainPageLocators, ProductPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


class ProductPage(BasePage):

    def add_to_cart(self):
        self.browser.find_elements(*MainPageLocators.ADD_CART_LINK)
        button = WebDriverWait(self.browser, 0).until(
            EC.element_to_be_clickable(MainPageLocators.ADD_CART_LINK)
        )
        button.click()

    def find_bookname_added(self):
        self.browser.find_elements(*MainPageLocators.ADD_CART_LINK)
        button = WebDriverWait(self.browser, 0).until(
            EC.element_to_be_clickable(MainPageLocators.ADD_CART_LINK)
        )
        button.click()

    def check_book_name(self):
        try:
            text1 = self.browser.find_element(*ProductPageLocators.BOOKNAME).text
            text2 = self.browser.find_element(*ProductPageLocators.BOOKNAME_ADDED).text

            assert text1 == text2, f"Названия не совпадают: {text1} != {text2}"

        except NoSuchElementException:
            raise AssertionError(f"Не найден один из элементов: {text1}, {text2}")

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"

    def should_be_disappeared(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"
