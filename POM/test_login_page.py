from .pages.login_page import LoginPage

# def test_guest_should_see_register_form(browser):
#     link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
#     page = LoginPage(browser, link)   # инициализируем Page Object, передаем в конструктор экземпляр драйвера и url адрес
#     page.open()                      # открываем страницу
#     page.should_be_register_form()          # выполняем метод страницы — переходим на страницу логина
#
# def test_guest_should_see_login_form(browser):
#     link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
#     page = LoginPage(browser, link)
#     page.open()
#     page.should_be_login_form()

def test_should_is_word_in_url(browser):
    link = "https://selenium1py.pythonanywhere.com/ru/accounts/login/"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_login_url()