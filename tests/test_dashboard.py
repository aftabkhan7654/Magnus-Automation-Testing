from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utilities.logger import LogGenerator
from pages.base_page import BasePage
from locators.dashboard_locators import DashboardLocators
from locators.login_locators import LoginLocators
from pages.login_page import LoginPage


class TestDashboard:

    def test_dashboard_loaded(self, driver):

        login = LoginPage(driver)
        dashboard = DashboardPage(driver)

        login.login(
            "training@jalaacademy.com",
            "jobprogram"
        )

        assert dashboard.is_dashboard_loaded()