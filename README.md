# Selenium Automation Framework

> Professional Selenium Automation Framework built using Python, Pytest and the Page Object Model (POM).

---

## Features

- Selenium WebDriver
- Python
- Pytest
- Page Object Model (POM)
- Driver Factory
- JSON Configuration
- External Test Data
- Retry Mechanism
- Logging
- Screenshot on Failure
- HTML Reports
- Modular Project Structure

---

## Tech Stack

- Python 3
- Selenium
- Pytest
- JSON
- Git
- GitHub

---

## Project Structure

```
QA_Automation_Framework/
│
├── config/
├── pages/
├── testdata/
├── tests/
├── utilities/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Framework Design

This framework follows the Page Object Model (POM).

Every page contains:

- Locators
- Business Methods
- Validation Methods

Utilities are separated for:

- Driver Management
- Logging
- Retry
- Screenshots
- Waiting Utilities

---

## How to Install

```bash
pip install -r requirements.txt
```

---

## Run Tests

```bash
pytest
```

---

## Generate HTML Report

```bash
pytest --html=reports/report.html
```

---

## Future Improvements

- Parallel Execution
- Cross Browser Testing
- Jenkins CI/CD Integration
- Docker Support
- Allure Reporting
- Data Driven Testing

---

## Author

**Pnc-Tech**

Python | Selenium | QA Automation
