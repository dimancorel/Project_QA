from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math
from pages.locators import BasePageLocators

class BasePage():
    def __init__(self, browser, url, timeout=10):
        self.browser = browser
        self.url = url
        # self.browser.implicitly_wait(timeout)

    def open(self):
        self.browser.get(self.url)

    # проверяет наличие элемента
    def is_element_present(self, how, what):
        try:
            self.browser.find_element(how, what)
        except (NoSuchElementException):
            return False
        return True

    def is_word_in_url(self, word):
        url = self.browser.current_url
        return word in url

    def solve_quiz_and_get_code(self):
        alert = self.browser.switch_to.alert
        x = alert.text.split(" ")[2]
        answer = str(math.log(abs((12 * math.sin(float(x))))))
        alert.send_keys(answer)
        alert.accept()
        try:
            alert = self.browser.switch_to.alert
            alert_text = alert.text
            print(f"Your code: {alert_text}")
            alert.accept()
        except NoAlertPresentException:
            print("No second alert presented")

    # until() ждёт появления, until_not() ждёт исчезновения.

    # упадет, как только увидит искомый элемент. Не появился: успех, тест зеленый.
    # until() ждёт, пока элемент появится. Элемент не появился за 4 секунды → TimeoutException → возвращает True.
    def is_not_element_present(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return True

        return False

    def is_element_present_with_wait(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return False

        return True


    # если элемент отсутствует уже в момент вызова until_not(), Selenium сразу вернёт успех.
    # Поэтому is_disappeared() может вернуть True, даже если элемент изначально вообще не появлялся

    # until_not() ждёт, пока элемент исчезнет.
    # Элемент отсутствует → сразу True от until_not(), затем метод возвращает False.
    # Элемент присутствует и не исчезает за 4 секунды → TimeoutException, метод возвращает True.
    # отсутствие элемента с ожиданием
    def is_element_dont_disappeared(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout, 0.8).until_not(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return True

        return False

    # is_disappeared: будет ждать до тех пор, пока элемент не исчезнет.
    # until_not() ждёт, пока элемент перестанет существовать. Элемент не исчез за 4 секунды → TimeoutException → возвращает False.
    def is_disappeared(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout, 1, TimeoutException). \
                until_not(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return False

        return True

    def go_to_login_page_2_method(self):
        link = self.browser.find_element(*BasePageLocators.LOGIN_LINK)
        link.click()

    def go_to_basket_page(self):
        link = self.browser.find_element(*BasePageLocators.BASKET_LINK)
        link.click()

    def should_be_login_link(self):
        assert self.is_element_present(*BasePageLocators.LOGIN_LINK), "Login link is not presented"

    #проверка того, что пользователь залогинен
    def should_be_authorized_user(self):
        assert self.is_element_present(*BasePageLocators.USER_ICON), "User icon is not presented," \
                                                                     " probably unauthorised user"