from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import configparser


config = configparser.ConfigParser()
config.read("config/config.ini")


class BasePage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(
            driver,
            int(config["DEFAULT"]["explicit_wait"])
        )

    def click(self, locator):

        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def enter_text(self, locator, text):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()

        element.send_keys(text)

    def get_text(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    def is_displayed(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).is_displayed()

    def find(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )