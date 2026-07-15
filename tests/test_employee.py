from pages.login_page import LoginPage
from pages.employee_page import EmployeePage
from pages.dashboard_page import DashboardPage
from test_data.employee_data import employee_data
import time


class TestEmployee:

    def test_open_create_employee(self, driver):

        login = LoginPage(driver)
        employee = EmployeePage(driver)
        dashboard = DashboardPage(driver)

        login.login(
            "training@jalaacademy.com",
            "jobprogram"
        )

        assert dashboard.is_dashboard_loaded()

        employee.open_create_employee()

        assert employee.is_create_page_open()

        employee.fill_employee_form(employee_data)

        employee.click_save()

        time.sleep(3)

        print("URL:", driver.current_url)
        print("Title:", driver.title)

        print(driver.page_source[:3000])

        driver.save_screenshot("after_save.png")
        time.sleep(2)
        
        employee.wait_for_search_page()
        time.sleep(2)
        
        employee.search_employee(
        employee_data["first_name"]
        )

        time.sleep(3)

        employee.verify_employee(employee_data)

        employee.delete_employee()

        time.sleep(3)

        employee.search_employee(employee_data["first_name"])

        time.sleep(3)

        # assert not employee.employee_exists()