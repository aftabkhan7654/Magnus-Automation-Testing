import pytest
import configparser
from utilities.screenshot import capture_screenshot
from utilities.driver_factory import DriverFactory


config = configparser.ConfigParser()
config.read("config/config.ini")




@pytest.fixture()

def driver():

    driver = DriverFactory.get_driver()

    driver.get(config["DEFAULT"]["base_url"])

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            capture_screenshot(driver, item.name)


# def pytest_configure(config):
#     config._metadata["Project"] = "Magnus Automation"
#     config._metadata["Tester"] = "Aftab Khan"
#     config._metadata["Browser"] = "Chrome"
#     config._metadata["Environment"] = "QA"