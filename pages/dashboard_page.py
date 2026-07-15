# 

from pages.base_page import BasePage
from locators.dashboard_locators import DashboardLocators


class DashboardPage(BasePage):

    def is_dashboard_loaded(self):
        return self.is_displayed(
            DashboardLocators.WELCOME_TEXT
        )

    def is_user_label_displayed(self):
        return self.is_displayed(
            DashboardLocators.USER_LABEL
        )