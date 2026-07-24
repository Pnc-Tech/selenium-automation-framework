# 🚀 Selenium Automation Framework

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-brightgreen?logo=selenium)
![Pytest](https://img.shields.io/badge/Pytest-Framework-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Active-success)

</p>

A professional Selenium Automation Framework built using **Python**, **Selenium WebDriver**, **Pytest**, and the **Page Object Model (POM)**.

This framework demonstrates industry-standard automation practices including reusable page objects, centralized configuration, logging, retry mechanisms, screenshot capture on failure, and HTML reporting.

---

# 📌 Features

- ✅ Selenium WebDriver
- ✅ Python
- ✅ Pytest
- ✅ Page Object Model (POM)
- ✅ Driver Factory
- ✅ External JSON Configuration
- ✅ External Test Data
- ✅ Retry Mechanism
- ✅ Explicit Wait Utilities
- ✅ Logging
- ✅ Screenshot on Test Failure
- ✅ HTML Report Generation
- ✅ Modular Project Structure

---

# 🛠 Tech Stack

- Python 3
- Selenium WebDriver
- Pytest
- JSON
- Git
- GitHub

---

# 🏗 Framework Architecture

```
Test Cases
      │
      ▼
Page Objects
      │
      ▼
Base Page
      │
      ▼
Utilities
      │
      ▼
Selenium WebDriver
      │
      ▼
Browser
```

---

# 📂 Project Structure

```
QA_Automation_Framework/

│
├── config/
│ ├── config.py
│ └── settings.json
│
├── pages/
│ ├── base_page.py
│ ├── home_page.py
│ ├── login_page.py
│ ├── products_page.py
│ ├── cart_page.py
│ └── checkout_page.py
│
├── testdata/
│
├── tests/
│ └── test_e2e.py
│
├── utilities/
│ ├── driver_factory.py
│ ├── logger.py
│ ├── retry.py
│ ├── screenshot.py
│ └── wait_utils.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙ Framework Design

This framework follows the **Page Object Model (POM)** design pattern.

Each Page Object contains:

- Locators
- Business Methods
- Validation Methods

Utilities are separated into reusable modules for:

- Driver Management
- Logging
- Explicit Waits
- Retry Handling
- Screenshot Capture
- Configuration Management

---

# 🚀 Installation

```bash
git clone https://github.com/Pnc-Tech/selenium-automation-framework.git

cd selenium-automation-framework

pip install -r requirements.txt
```

---

# ▶ Running Tests

```bash
pytest
```

---

# 📊 Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

# 🔮 Future Enhancements

- Parallel Execution (pytest-xdist)
- Cross Browser Testing
- Jenkins CI/CD Integration
- Docker Support
- Allure Reporting
- Data Driven Testing
- GitHub Actions Integration

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Pnc-Tech**

Python • Selenium • QA Automation • Test Automation
