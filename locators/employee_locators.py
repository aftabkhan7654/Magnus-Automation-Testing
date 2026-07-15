from selenium.webdriver.common.by import By


class EmployeeLocators:

    # Navigation
    EMPLOYEE_MENU = (By.XPATH, "//i[@class='fa fa-users']/parent::a")
    CREATE_MENU = (
    By.XPATH,
    "//ul[contains(@class,'treeview-menu')]//a[contains(@href,'Employee/Create')]"
    )
    # Employee Form
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "EmailId")
    MOBILE = (By.ID, "MobileNo")
    DOB = (By.ID, "DOB")

    MALE = (By.ID, "rdbMale")
    FEMALE = (By.ID, "rdbFemale")

    ADDRESS = (By.ID, "Address")

    COUNTRY = (By.ID, "CountryId")
    CITY = (By.ID, "CityId")

    SAVE = (
        By.XPATH,
        "//button[contains(text(),'Save')]"
    )

    CANCEL = (
        By.XPATH,
        "//a[contains(text(),'Cancel')]"
    )

    SEARCH_NAME = (By.ID, "Name")

    SEARCH_BUTTON = (By.ID, "btnSearch")

    FIRST_ROW_FIRST_NAME = (
    By.XPATH,
    "//table/tbody/tr[1]/td[1]"
    )

    FIRST_ROW_LAST_NAME = (
    By.XPATH,
    "//table/tbody/tr[1]/td[2]"
    )

    FIRST_ROW_MOBILE = (
    By.XPATH,
    "//table/tbody/tr[1]/td[3]"
     )

    FIRST_ROW_EMAIL = (
    By.XPATH,
    "//table/tbody/tr[1]/td[4]"
     )

     # Delete button (first row)
    DELETE_BUTTON = (
        By.XPATH,
        "//table/tbody/tr[1]//a[@title='Delete']"
     )

    # SweetAlert Yes button
    DELETE_CONFIRM = (
        By.XPATH,
        "//button[contains(@class,'swal2-confirm')]"
     )
