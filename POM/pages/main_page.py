from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.locators import MainPageLocators

class MainPage(BasePage):
    def go_to_login_page_1_method(self):
        link = self.browser.find_element(*MainPageLocators.LOGIN_LINK)
        link.click()
        return LoginPage(browser=self.browser, url=self.browser.current_url)

    # pass

# # старая версия
# class MainPage(BasePage):
#     def __init__(self, *args, **kwargs):
#         super(MainPage, self).__init__(*args, **kwargs)

