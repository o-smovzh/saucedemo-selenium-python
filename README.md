# SauceDemo UI Test Automation — Python

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Selenium](https://img.shields.io/badge/Selenium-4.18-green?logo=selenium)
![Pytest](https://img.shields.io/badge/Pytest-8.1-blue)
![WebDriverManager](https://img.shields.io/badge/WebDriverManager-4.0-orange)

A production-ready UI test automation framework for [saucedemo.com](https://www.saucedemo.com) built with **Selenium 4**, **pytest**, and **WebDriverManager**, following the **Page Object Model (POM)** design pattern.

---

## Features

- **Page Object Model (POM)** — clean separation of locators, actions, and test logic
- **BasePage** — centralized WebDriver utilities (explicit waits, click, type, getText)
- **pytest fixtures** — modular, layered setup via `conftest.py` (driver → login → inventory)
- **WebDriverManager** — automatic ChromeDriver setup, no manual driver management
- **HTML test report** — auto-generated via `pytest-html`
- **21 tests** covering Login, Product Listing & Sorting, Cart, Checkout, and Logout
- **CI/CD ready** — headless mode toggle for pipeline execution

---

## Project Structure

```
saucedemo-pytest/
├── conftest.py                  # Shared fixtures: driver, login_page, inventory_page
├── pytest.ini                   # pytest config (HTML report, test path)
├── requirements.txt
├── pages/
│   ├── base_page.py             # Shared WebDriver utilities
│   ├── login_page.py
│   ├── inventory_page.py        # Product listing, sorting, SortOption enum
│   ├── cart_page.py
│   ├── checkout_page.py         # Step 1, Step 2, confirmation
│   └── menu_page.py             # Burger menu & logout
└── tests/
    ├── test_login.py            # 5 tests
    ├── test_inventory.py        # 7 tests
    ├── test_cart_checkout.py    # 7 tests
    └── test_logout.py           # 4 tests
```

---

## Test Coverage

| Test File | Count | Scenarios |
|---|---|---|
| `test_login.py` | 5 | Valid login, invalid password, empty fields, locked-out user |
| `test_inventory.py` | 7 | Page loads, sort A→Z / Z→A / price asc / price desc, cart badge, multiple items |
| `test_cart_checkout.py` | 7 | View cart, remove item, continue shopping, checkout validation, end-to-end |
| `test_logout.py` | 4 | Menu opens, logout redirect, access control after logout, re-login |

---

## Prerequisites

- Python 3.9+
- Google Chrome installed

> No manual ChromeDriver setup — WebDriverManager handles it automatically.

---

## Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/your-username/saucedemo-selenium-python.git
cd saucedemo-selenium-python

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run all tests (generates report.html)
pytest

# 5. Run a specific file
pytest tests/test_login.py

# 6. Run a specific test
pytest tests/test_login.py::TestLogin::test_valid_login

# 7. Run by keyword
pytest -k "login"
```

---

## Test Report

An HTML report is auto-generated after every run:

```bash
pytest
# opens report.html in your project root
```

---

## Configuration

| Setting | File | How to change |
|---|---|---|
| Headless mode | `conftest.py` | Uncomment `--headless=new` option |
| Credentials | `conftest.py` | Update the constants at the top |
| Wait timeout | `pages/base_page.py` | Change `DEFAULT_TIMEOUT` |
| Report output | `pytest.ini` | Change `--html=report.html` path |

---

## Running Headless (CI/CD)

Uncomment this line in `conftest.py`:

```python
options.add_argument("--headless=new")
```

---

## How Fixtures Work

Fixtures in `conftest.py` are layered for maximum reuse:

```
driver          →  creates ChromeDriver, quits after test
  └── login_page      →  navigates to saucedemo.com, returns LoginPage
        └── inventory_page    →  logs in as standard_user, returns InventoryPage
              └── inventory_with_item  →  adds first item to cart
```

Tests declare only the fixture they need — pytest injects the rest automatically.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Language |
| Selenium WebDriver 4 | Browser automation |
| pytest 8 | Test framework |
| pytest-html | HTML test reports |
| WebDriverManager | Automatic ChromeDriver setup |

---

## Author

**Oleksandr Smovzh** — QA Automation Engineer  
[LinkedIn](https://linkedin.com/in/your-profile) · [GitHub](https://github.com/your-username)
