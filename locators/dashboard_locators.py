from selenium.webdriver.common.by import By


class DashboardLocators:

    WELCOME_TEXT = (
        By.XPATH,
        "//h1[text()='Welcome to JALA Academy']"
    )

    USER_LABEL = (
        By.XPATH,
        "//small[text()='User']"
    )