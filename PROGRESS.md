# Playwright Python Enterprise Framework - Progress

## Project Goal

Build an enterprise-grade Playwright Automation Framework using Python, following industry best practices.

**Application Under Test:** https://www.saucedemo.com/

---

# Sprint 1 - Framework Foundation

## Environment Setup

- [x] Installed Python
- [x] Created Virtual Environment
- [x] Activated Virtual Environment
- [x] Installed Playwright
- [x] Installed Pytest
- [x] Installed pytest-html
- [x] Installed pytest-playwright
- [x] Installed Playwright Browsers

Commands Used

```bash
python -m venv venv

venv\Scripts\activate

pip install playwright
pip install pytest
pip install pytest-playwright
pip install pytest-html

playwright install
```

---

## Project Structure

Created folders

```
config/
pages/
tests/
utils/
logs/
reports/
screenshots/
test_data/
```

Created files

```
conftest.py
pytest.ini
README.md
requirements.txt

config/config.py

utils/logger.py
```

---

## Pytest Configuration

Configured:

- testpaths
- python_files
- python_functions
- html reporting

Example

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = -v --html=reports/report.html --self-contained-html
```

---

## Configuration Management

Created

```
config/config.py
```

Added

- BASE_URL
- BROWSER
- HEADLESS
- TIMEOUT

Purpose

- Avoid hardcoded values
- Centralized configuration
- Easy environment management

---

## Logging

Created

```
utils/logger.py
```

Implemented

- Custom logger
- File logging
- Automatic logs folder creation
- Timestamp
- Log Level
- Formatter

Log File

```
logs/test.log
```

---

## Browser Fixture

Created

```
conftest.py
```

Implemented

- Playwright Fixture
- Browser Launch
- Browser Context
- New Page
- Timeout Configuration
- Browser Cleanup

Supported Browsers

- Chromium
- Firefox
- WebKit

---

## HTML Reports

Configured

```
reports/report.html
```

Generated automatically after test execution.

---

## Tests Created

### test_open_site.py

Checks

- Launch Browser
- Open SauceDemo
- Verify Page Title

Status

✅ Completed

---

### test_valid_login.py

Checks

- Enter Username
- Enter Password
- Click Login
- Verify Inventory Page

Status

✅ Completed

---

### test_logger.py

Checks

- Logger Configuration
- Log File Creation

Status

✅ Completed

---

## Problems Solved

### Problem 1

Pytest HTML plugin missing

Solution

Installed

```
pip install pytest-html
```

---

### Problem 2

ImportError in config.py

Cause

Incorrect configuration variables.

Solution

Updated

```
BROWSER
HEADLESS
TIMEOUT
BASE_URL
```

---

### Problem 3

Pytest collected 0 items

Cause

Incorrect test naming.

Solution

Used

```
test_*.py
```

and

```
test_*
```

---

### Problem 4

Logger not creating test.log

Cause

Using basicConfig()

Solution

Implemented custom FileHandler.

---

### Problem 5

ModuleNotFoundError

```
No module named 'utils'
```

Cause

Running

```
python tests/test_logger.py
```

Solution

Run tests using

```bash
pytest tests/test_logger.py
```

or

```bash
python -m tests.test_logger
```

---

# Current Project Structure

```
playwright-python-framework/

config/
    config.py

pages/

tests/
    test_open_site.py
    test_valid_login.py
    test_logger.py

utils/
    logger.py

logs/
    test.log

reports/
    report.html

screenshots/

test_data/

conftest.py
pytest.ini
requirements.txt
README.md
```

---

# Skills Learned

- Virtual Environment
- Python Package Management
- Playwright Installation
- Pytest
- Fixtures
- Configuration Management
- Logging
- Browser Context
- HTML Reporting
- Playwright Locators
- Assertions
- Basic UI Automation

---

# Sprint 1 Status

| Task | Status |
|-------|--------|
| Environment Setup | ✅ |
| Project Structure | ✅ |
| Pytest Configuration | ✅ |
| Config Management | ✅ |
| Logger | ✅ |
| Browser Fixture | ✅ |
| HTML Reports | ✅ |
| First Test | ✅ |
| Login Test | ✅ |

Sprint 1 Completion: **100%**

---

# Next Sprint

Sprint 2 - Page Object Model (POM)

Planned Work

- [ ] BasePage
- [ ] LoginPage
- [ ] InventoryPage
- [ ] CartPage
- [ ] CheckoutPage
- [ ] Reusable Actions
- [ ] Locators
- [ ] Better Assertions
- [ ] Screenshot on Failure