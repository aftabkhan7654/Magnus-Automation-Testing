from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from locators.employee_locators import EmployeeLocators
from selenium.webdriver.support import expected_conditions as EC
import time


class EmployeePage(BasePage):

    def is_create_page_open(self):
     return "/Employee/Create" in self.driver.current_url

     time.sleep(2)

    def open_create_employee(self):

      self.click(EmployeeLocators.EMPLOYEE_MENU)

      self.wait.until(
        EC.element_to_be_clickable(EmployeeLocators.CREATE_MENU)
        ).click()

      time.sleep(2)

    def fill_employee_form(self, data):
        
        time.sleep(2)

        self.enter_text(
            EmployeeLocators.FIRST_NAME,
            data["first_name"]
        )

        time.sleep(2)

        self.enter_text(
            EmployeeLocators.LAST_NAME,
            data["last_name"]
        )

        time.sleep(2)

        self.enter_text(
            EmployeeLocators.EMAIL,
            data["email"]
        )

        time.sleep(2)

        self.enter_text(
            EmployeeLocators.MOBILE,
            data["mobile"]
        )

        time.sleep(2)

        self.enter_text(
            EmployeeLocators.DOB,
            data["dob"]
        )

        if data["gender"].lower() == "male":
            self.click(EmployeeLocators.MALE)
        else:
            self.click(EmployeeLocators.FEMALE)

        time.sleep(2)

        self.enter_text(
            EmployeeLocators.ADDRESS,
            data["address"]
        )

        time.sleep(2)

        Select(
            self.find(EmployeeLocators.COUNTRY)
        ).select_by_visible_text(data["country"])

        time.sleep(2)

        Select(
        self.find(EmployeeLocators.CITY)
        ).select_by_visible_text(data["city"])

        time.sleep(2)

    def click_save(self):
        save_btn = self.wait.until(
        EC.element_to_be_clickable(EmployeeLocators.SAVE)
       )

      # Scroll into view
        self.driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        save_btn
        )

       # Normal click
        save_btn.click()

    print("Clicked Save button")

    def wait_for_search_page(self):
     self.wait.until(
        EC.url_contains("/Employee/Search")
     )

    def search_employee(self, employee_name):

      self.enter_text(
        EmployeeLocators.SEARCH_NAME,
        employee_name
      )

      self.click(EmployeeLocators.SEARCH_BUTTON)

    def verify_employee(self, data):

     first_name = self.get_text(
        EmployeeLocators.FIRST_ROW_FIRST_NAME
     )

     last_name = self.get_text(
        EmployeeLocators.FIRST_ROW_LAST_NAME
     )

     mobile = self.get_text(
        EmployeeLocators.FIRST_ROW_MOBILE
     )

     email = self.get_text(
        EmployeeLocators.FIRST_ROW_EMAIL
     )

     assert first_name == data["first_name"]
     assert last_name == data["last_name"]
     assert mobile == data["mobile"]
     assert email == data["email"]

    def delete_employee(self):

      self.wait.until(
        EC.element_to_be_clickable(
            EmployeeLocators.DELETE_BUTTON
        )
        ).click()

      self.wait.until(
        EC.element_to_be_clickable(
            EmployeeLocators.DELETE_CONFIRM
        )
      ).click()

    def verify_employee(self, data):

      assert self.get_text(
        EmployeeLocators.FIRST_ROW_FIRST_NAME
      ) == data["first_name"]

      assert self.get_text(
        EmployeeLocators.FIRST_ROW_LAST_NAME
      ) == data["last_name"]

      assert self.get_text(
        EmployeeLocators.FIRST_ROW_MOBILE
      ) == data["mobile"]

      assert self.get_text(
        EmployeeLocators.FIRST_ROW_EMAIL
      ) == data["email"]

    def employee_exists(self):

     try:
        self.wait.until(
            EC.visibility_of_element_located(
                EmployeeLocators.FIRST_ROW_FIRST_NAME
            )
        )
        return True
     except TimeoutException:
        return False