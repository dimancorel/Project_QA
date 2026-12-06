from pages.product_page import ProductPage
from pages.basket_page import BasketPage
from pages.login_page import LoginPage
import time
import pytest


def test_guest_should_see_login_link_on_product_page(browser):
    link = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
    page = ProductPage(browser, link)
    page.open()
    page.should_be_login_link()

@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    link = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
    page = ProductPage(browser, link)
    page.open()
    page.should_be_login_link()


@pytest.mark.xfail(reason="Баг ещё не исправлен")
def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    tovar_url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    tovar = ProductPage(browser, tovar_url)
    tovar.open()
    tovar.add_to_cart()
    tovar.should_not_be_success_message()


def test_guest_cant_see_success_message(browser):
    tovar_url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    tovar = ProductPage(browser, tovar_url)
    tovar.open()
    tovar.should_not_be_success_message()


@pytest.mark.xfail(reason="Баг ещё не исправлен")
def test_message_disappeared_after_adding_product_to_basket(browser):
    tovar_url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    tovar = ProductPage(browser, tovar_url)
    tovar.open()
    tovar.add_to_cart()
    tovar.should_be_disappeared()


@pytest.mark.basket_test
class TestUserAddToBasketFromProductPage():
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        main_page_url = "http://selenium1py.pythonanywhere.com/ru/accounts/login/"
        password = 'dugfhsui7632bhj'
        email = str(time.time()) + "@fakemail.org"
        page = LoginPage(browser, main_page_url)
        page.open()
        page.register_new_user(email, password)
        time.sleep(7)
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        tovar_url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        tovar = ProductPage(browser, tovar_url)
        tovar.open()
        tovar.should_not_be_success_message()

    @pytest.mark.need_review
    @pytest.mark.parametrize('link',
                             ["http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer6",
                              pytest.param(
                                  "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer7",
                                  marks=pytest.mark.xfail(reason="Известный баг")),
                              "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer8"])
    def test_user_can_add_product_to_basket(self, browser, link):
        page = ProductPage(browser,
                           link)  # инициализируем Page Object, передаем в конструктор экземпляр драйвера и url адрес
        page.open()
        page.add_to_cart()
        time.sleep(1)
        page.solve_quiz_and_get_code()  # выполняем метод страницы — переходим на страницу логина
        time.sleep(1)
        page.check_book_name()


@pytest.mark.need_review
@pytest.mark.parametrize('link',
                         ["http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer6",
                          pytest.param(
                              "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer7",
                              marks=pytest.mark.xfail(reason="Известный баг")),
                          "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer8"])


def test_guest_can_add_product_to_basket(browser, link):
    page = ProductPage(browser,
                       link)  # инициализируем Page Object, передаем в конструктор экземпляр драйвера и url адрес
    page.open()
    page.add_to_cart()
    time.sleep(1)
    page.solve_quiz_and_get_code()  # выполняем метод страницы — переходим на страницу логина
    time.sleep(1)
    page.check_book_name()

@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page_positive(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    page = BasketPage(browser, link)
    page.open()
    page.go_to_basket_page()
    page.should_not_be_purchase_button()
    page.should_be_text_empty_basket()

@pytest.mark.need_review
@pytest.mark.xfail(reason="Баг ещё не исправлен")
def test_guest_cant_see_product_in_basket_opened_from_product_page_negative(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    page = BasketPage(browser, link)
    page.open()
    page.go_to_basket_page()
    page.should_be_purchase_button()
    page.should_not_be_text_empty_basket()
