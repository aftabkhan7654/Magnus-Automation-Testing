import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utilities.logger import LogGenerator
from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from locators.dashboard_locators import DashboardLocators


logger = LogGenerator.get_logger()


class TestLogin:

    def test_valid_login(self, driver):

        logger.info("Executing Valid Login Test")

        login = LoginPage(driver)
        dashboard = DashboardPage(driver)

        login.login(
            "training@jalaacademy.com",
            "jobprogram"
        )

        assert dashboard.is_dashboard_loaded()
        assert dashboard.is_user_label_displayed()

        logger.info("Valid Login Passed")

    def test_invalid_username(self, driver):

        logger.info("Executing Invalid Username Test")

        login = LoginPage(driver)

        login.login(
            "wrong@test.com",
            "jobprogram"
        )

        assert login.is_login_page_displayed()

    def test_invalid_password(self, driver):

        logger.info("Executing Invalid Password Test")

        login = LoginPage(driver)

        login.login(
            "training@jalaacademy.com",
            "wrong123"
        )

        assert login.is_login_page_displayed()

    def test_invalid_credentials(self, driver):

        logger.info("Executing Invalid Credentials Test")

        login = LoginPage(driver)

        login.login(
            "wrong@test.com",
            "wrong123"
        )

        assert login.is_login_page_displayed()

    def test_blank_username(self, driver):

        logger.info("Executing Blank Username Test")

        login = LoginPage(driver)

        login.login(
            "",
            "jobprogram"
        )

        assert login.is_login_page_displayed()

    def test_blank_password(self, driver):

        logger.info("Executing Blank Password Test")

        login = LoginPage(driver)

        login.login(
            "training@jalaacademy.com",
            ""
        )

        assert login.is_login_page_displayed()

    def test_blank_credentials(self, driver):

        logger.info("Executing Blank Credentials Test")

        login = LoginPage(driver)

        login.login(
            "",
            ""
        )

        assert login.is_login_page_displayed()