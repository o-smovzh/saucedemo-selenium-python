import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# ── Credentials ───────────────────────────────────────────────────────────────
STANDARD_USER    = "standard_user"
LOCKED_USER      = "locked_out_user"
PROBLEM_USER     = "problem_user"
VALID_PASSWORD   = "secret_sauce"
INVALID_PASSWORD = "wrong_password"


def pytest_addoption(parser):
    parser.addoption(
        "--headless", action="store_true", default=False,
        help="Run tests in headless mode"
    )


# ── WebDriver fixture (function-scoped: fresh browser per test) ───────────────
@pytest.fixture
def driver(request):
    options = Options()

    # Run headless if --headless flag passed OR if running in CI
    headless = request.config.getoption("--headless") or os.getenv("CI") == "true"
    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    _driver = webdriver.Chrome(service=service, options=options)
    _driver.delete_all_cookies()

    yield _driver

    _driver.quit()


# ── Convenience fixtures ──────────────────────────────────────────────────────
@pytest.fixture
def login_page(driver):
    """Navigates to the login page and returns a LoginPage instance."""
    page = LoginPage(driver)
    page.navigate_to()
    return page


@pytest.fixture
def inventory_page(login_page):
    """Logs in as standard_user and returns an InventoryPage instance."""
    return login_page.login(STANDARD_USER, VALID_PASSWORD)


@pytest.fixture
def inventory_with_item(inventory_page):
    """Logs in, adds the first item to cart, and returns the InventoryPage."""
    inventory_page.add_first_item_to_cart()
    return inventory_page
