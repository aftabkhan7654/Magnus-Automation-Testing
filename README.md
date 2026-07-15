# Magnus Automation Framework

A Selenium-Python automation framework built using the **Page Object Model (POM)** design pattern for automating the Magnus web application.

## Project Overview

This project automates the Magnus application using Selenium WebDriver with Pytest. The framework follows industry-standard practices including:

- Page Object Model (POM)
- Pytest Test Framework
- Explicit Waits
- Logging
- HTML Reports
- Screenshot Capture on Failure
- Reusable Base Page
- Test Data Separation
- Modular Project Structure

---

## Technology Stack

- Python 3.14
- Selenium WebDriver
- Pytest
- Pytest HTML Reports
- WebDriver Manager
- Chrome Browser

---

## Framework Structure

```
Magnus-Automation/
│
├── config/
│   └── config.py
│
├── locators/
│   ├── login_locators.py
│   ├── dashboard_locators.py
│   └── employee_locators.py
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   └── employee_page.py
│
├── reports/
│   └── report.html
│
├── screenshots/
│
├── test_data/
│   └── employee_data.py
│
├── tests/
│   ├── test_login.py
│   ├── test_dashboard.py
│   └── test_employee.py
│
├── utilities/
│   ├── logger.py
│   └── read_properties.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Features Automated

## Login Module

### Positive Test Cases

- Valid Login
- Successful Dashboard Navigation

### Negative Test Cases

- Invalid Username
- Invalid Password
- Invalid Username and Password
- Blank Username
- Blank Password
- Blank Username and Password

### Validations

- Dashboard Loaded Successfully
- Login Error Validation
- Successful Logout

---

## Dashboard Module

- Dashboard Verification
- Welcome Text Verification
- Logged-in User Verification

---

## Employee Module

### Navigation

- Login
- Navigate to Employee Menu
- Open Create Employee Page

### Create Employee

Automated filling of:

- First Name
- Last Name
- Email
- Mobile Number
- Date of Birth
- Gender
- Address
- Country
- City
- Skills (Planned)
- Save Employee

### Employee Search

- Search by Employee Name
- Verify Employee Details

Verified Fields

- First Name
- Last Name
- Email
- Mobile Number

### Delete Employee

- Delete Employee
- Handle Confirmation Popup
- Verify Employee Deletion

---

# Framework Features

## Page Object Model

Every page is separated into:

- Locators
- Page Actions
- Test Classes

This improves:

- Maintainability
- Readability
- Reusability

---

## Base Page

Common reusable methods:

- click()
- enter_text()
- get_text()
- clear()
- wait()
- explicit waits

---

## Reporting

HTML Report generation using:

```
pytest-html
```

Reports are generated under:

```
reports/report.html
```

---

## Screenshot Capture

Automatic screenshots are captured whenever a test fails.

Location:

```
screenshots/
```

Screenshot filename format:

```
testname_YYYYMMDD_HHMMSS.png
```

---

## Logging

Framework uses Python Logging.

Logs include:

- Test Start
- Test Completion
- Login Status
- Employee Creation
- Search
- Delete
- Failures

---

## Running Tests

Run all tests

```bash
py -m pytest
```

Run Login Tests

```bash
py -m pytest tests/test_login.py -v -s
```

Run Dashboard Tests

```bash
py -m pytest tests/test_dashboard.py -v -s
```

Run Employee Tests

```bash
py -m pytest tests/test_employee.py -v -s
```

Generate HTML Report

```bash
py -m pytest --html=reports/report.html
```

---

## Current Status

### Completed

- Framework Setup
- Base Page
- Login Automation
- Login Validation
- Dashboard Verification
- Employee Navigation
- Employee Creation
- Employee Search
- Employee Verification
- Employee Delete
- Screenshot on Failure
- Logging
- HTML Reports

---

## Planned Enhancements

- Edit Employee
- Employee Search Filters
- Data Driven Testing using Excel
- Cross Browser Testing
- Parallel Execution (Pytest-xdist)
- Jenkins CI/CD Integration
- GitHub Actions Pipeline
- Docker Execution
- Allure Reporting
- Excel Utility
- Random Test Data Generator
- API Automation
- Database Validation

---

## Design Pattern

- Page Object Model (POM)
- Data Driven Framework
- Utility Based Architecture

---

## Author

**Aftab Khan**

QA Automation Engineer

GitHub: https://github.com/<your-github-username>

---

## Project Status

**Work in Progress**

This framework is actively being enhanced by adding automation for all modules available in the Magnus application while following industry best practices.