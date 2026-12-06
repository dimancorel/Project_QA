from selenium.webdriver.common.by import By


class BasePageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    LOGIN_LINK_INVALID = (By.CSS_SELECTOR, "#login_link_inc")
    BASKET_LINK = (By.CSS_SELECTOR, ".basket-mini .btn")
    BASKET_PURCHASE = (By.CSS_SELECTOR, "[href *= 'checkout']")
    BASKET_EMPTY_TEXT = (By.XPATH, '//*[@id="content_inner"]//p[contains(text(), "basket is empty")]')


class MainPageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    ADD_CART_LINK = (By.CSS_SELECTOR, ".btn.btn-add-to-basket")


class LoginPageLocators():
    LOGIN_FORM = (By.CSS_SELECTOR, "#login_form")
    REGISTER_FORM = (By.CSS_SELECTOR, "#register_form")


class ProductPageLocators():
    BOOKNAME = (By.CSS_SELECTOR, ".product_main h1")
    BOOKNAME_ADDED = (By.CSS_SELECTOR, ".alertinner strong")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")