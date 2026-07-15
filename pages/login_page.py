from pages.base_page import BasePage
from utilities.logger import LogGenerator
from pages.dashboard_page import DashboardPage
from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def enter_username(self, username):
        self.enter_text(LoginLocators.USERNAME, username)

    def enter_password(self, password):
        self.enter_text(LoginLocators.PASSWORD, password)

    def click_login(self):
        self.click(LoginLocators.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_login_page_displayed(self):
        return self.is_displayed(LoginLocators.LOGIN_BUTTON)

    def get_title(self):
        return self.driver.title