from pages.base_page import BasePage
from pages.locators import BasePageLocators


class BasketPage(BasePage):
    def should_not_be_purchase_button(self):
        assert self.is_not_element_present(*BasePageLocators.BASKET_PURCHASE), \
            "Purchase button is present, but should not be"

    def should_be_purchase_button(self):
        assert self.is_element_present_with_wait(*BasePageLocators.BASKET_PURCHASE), \
            "Purchase button not present, but should be"

    def should_not_be_text_empty_basket(self):
        assert self.is_not_element_present(*BasePageLocators.BASKET_EMPTY_TEXT), \
            "'Empty cart' is present, but should not be"

    def should_be_text_empty_basket(self):
        assert self.is_element_present_with_wait(*BasePageLocators.BASKET_EMPTY_TEXT), \
            "'Empty cart' not present, but should be"
