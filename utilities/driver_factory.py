from selenium import webdriver
import configparser

config = configparser.ConfigParser()
config.read("config/config.ini")


class DriverFactory:

    @staticmethod
    def get_driver():

        browser = config["DEFAULT"]["browser"].lower()

        if browser == "chrome":

            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")

            driver = webdriver.Chrome(options=options)

        else:
            raise Exception(f"Browser '{browser}' is not supported.")

        driver.implicitly_wait(
            int(config["DEFAULT"]["implicit_wait"])
        )

        return driver