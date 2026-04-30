from selenium.webdriver.common.by import By
from pages.base_page import BasePage

BASE_URL = "https://www.saucedemo.com/"


class LoginPage(BasePage):
    """Page Object for https://www.saucedemo.com/
    Covers: login form, error messages, and navigation to inventory.
    """

    # ── Locators ──────────────────────────────────────────────────────────────
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CSS_SELECTOR, "[data-test='error']")

    # ── Actions ───────────────────────────────────────────────────────────────
    def navigate_to(self):
        self.driver.get(BASE_URL)

    def enter_username(self, username):
        self._type(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self._type(self.PASSWORD_INPUT, password)

    def click_login(self):
        self._click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Full login flow — returns an InventoryPage on success."""
        from pages.inventory_page import InventoryPage
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return InventoryPage(self.driver)

    # ── Assertions ────────────────────────────────────────────────────────────
    def is_error_displayed(self):
        return self._is_displayed(self.ERROR_MESSAGE)

    def get_error_message(self):
        return self._get_text(self.ERROR_MESSAGE)

    def is_on_login_page(self):
        return self.driver.current_url == BASE_URL
