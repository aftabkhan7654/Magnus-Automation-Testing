from selenium.webdriver.common.by import By


class LoginLocators:

    USERNAME = (By.ID, "UserName")
    PASSWORD = (By.ID, "Password")
    LOGIN_BUTTON = (By.ID, "btnLogin")