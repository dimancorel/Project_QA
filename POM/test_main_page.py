from pages.base_page import BasePage
from pages.main_page import MainPage
from pages.basket_page import BasketPage
from pages.product_page import ProductPage
import pytest
from pages.login_page import LoginPage


def test_guest_should_see_register_form(browser):
    link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
    page = LoginPage(browser, link)  # инициализируем Page Object, передаем в конструктор экземпляр драйвера и url адрес
    page.open()  # открываем страницу
    page.should_be_register_form()  # выполняем метод страницы — переходим на страницу логина


def test_guest_should_see_login_form(browser):
    link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_login_form()


def test_should_is_word_in_url(browser):
    link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_login_page()


def test_guest_can_go_to_login_page_1_method(browser):
    link = "http://selenium1py.pythonanywhere.com"
    page = MainPage(browser, link)
    page.open()
    login_page = page.go_to_login_page_1_method()
    login_page.should_be_login_page()


def test_guest_can_go_to_login_page_2_method(browser):
    link = "http://selenium1py.pythonanywhere.com"
    page = BasePage(browser, link)
    page.open()
    page.go_to_login_page_2_method()
    login_page = LoginPage(browser, browser.current_url)
    login_page.should_be_login_page()


def test_guest_should_see_login_link(browser):
    link = "http://selenium1py.pythonanywhere.com/"
    page = ProductPage(browser, link)
    page.open()
    page.should_be_login_link()


def test_guest_cant_see_product_in_basket_opened_from_main_page_positive(browser):
    link = "http://selenium1py.pythonanywhere.com/"
    page = BasketPage(browser, link)
    page.open()
    page.go_to_basket_page()
    page.should_not_be_purchase_button()
    page.should_be_text_empty_basket()


@pytest.mark.xfail(reason="Баг ещё не исправлен")
def test_guest_cant_see_product_in_basket_opened_from_main_negative(browser):
    link = "http://selenium1py.pythonanywhere.com/"
    page = BasketPage(browser, link)
    page.open()
    page.go_to_basket_page()
    page.should_be_purchase_button()
    page.should_not_be_text_empty_basket()
