# Playwright Python Enterprise Automation Framework

A scalable and maintainable UI Automation Framework built using **Python**, **Playwright**, and **Pytest**, following enterprise automation best practices.

---

## Project Objective

This project demonstrates how to build an enterprise-grade Playwright automation framework from scratch using Python.

The framework is designed to be:

- Scalable
- Reusable
- Easy to Maintain
- CI/CD Ready
- Cross Browser Compatible
- Page Object Model (POM) based

**Application Under Test**

https://www.saucedemo.com/

---

# Technology Stack

| Technology | Version |
|------------|----------|
| Python | 3.13+ |
| Playwright | Latest |
| Pytest | Latest |
| pytest-html | Latest |
| VS Code | Latest |

---

# Project Structure

```
playwright-python-framework/
│
├── config/
│   └── config.py
│
├── pages/
│
├── tests/
│   ├── test_logger.py
│   ├── test_open_site.py
│   └── test_valid_login.py
│
├── utils/
│   └── logger.py
│
├── logs/
│   └── test.log
│
├── reports/
│   └── report.html
│
├── screenshots/
│
├── test_data/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── PROGRESS.md
```

---

# Features Implemented

## Sprint 1

- Project Setup
- Virtual Environment
- Playwright Installation
- Pytest Configuration
- HTML Reporting
- Logging
- Browser Fixture
- Configuration Management
- Cross Browser Support
- Browser Context
- Sample UI Tests

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Playwright Browsers

```bash
playwright install
```

---

# Running Tests

Run all tests

```bash
pytest
```

Run a specific test

```bash
pytest tests/test_valid_login.py
```

Run with verbose output

```bash
pytest -v
```

---

# Reports

HTML Report

```
reports/report.html
```

Logs

```
logs/test.log
```

---

# Current Test Cases

## Open Application

- Launch Browser
- Navigate to SauceDemo
- Verify Page Title

---

## Valid Login

- Enter Username
- Enter Password
- Click Login
- Verify Inventory Page

---

## Logger Validation

- Verify logger configuration
- Verify log file generation

---

# Configuration

Configuration is managed from:

```
config/config.py
```

Example

```python
BASE_URL = "https://www.saucedemo.com/"

BROWSER = "chromium"

HEADLESS = False

TIMEOUT = 30000
```

---

# Supported Browsers

- Chromium
- Firefox
- WebKit

---

# Logging

Custom logging has been implemented using Python's logging module.

Example

```python
from utils.logger import logger

logger.info("Opening Login Page")
logger.error("Login Failed")
```

Generated Log File

```
logs/test.log
```

---

# Framework Components

| Component | Status |
|-----------|--------|
| Virtual Environment | ✅ |
| Playwright Setup | ✅ |
| Pytest | ✅ |
| HTML Reports | ✅ |
| Logging | ✅ |
| Browser Fixture | ✅ |
| Config Management | ✅ |
| Sample Tests | ✅ |

---

# Roadmap

## Sprint 2

- Base Page
- Page Object Model
- Login Page
- Inventory Page
- Cart Page
- Checkout Page
- Reusable Actions

---

## Sprint 3

- JSON Test Data
- Custom Assertions
- Screenshot on Failure
- Retry Mechanism
- Utility Methods

---

## Sprint 4

- Allure Reports
- Parallel Execution
- Docker Support
- GitHub Actions CI/CD
- Cross Browser Execution
- Environment Support
- API Testing
- Network Interception

---

# Best Practices Followed

- Page Object Model (Upcoming)
- Reusable Fixtures
- Centralized Configuration
- Logging
- HTML Reporting
- Clean Project Structure
- Pytest Fixtures
- Cross Browser Ready

---

# Author

Built as part of a hands-on learning journey to master **Playwright with Python** and develop an enterprise-ready UI automation framework.

---

# Project Status

**Sprint 1 Completed ✅**

Current Progress: **Framework Foundation Completed**

Next Milestone: **Sprint 2 – Page Object Model (POM)**