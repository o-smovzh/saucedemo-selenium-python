from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class MenuPage(BasePage):
    """Page Object for the burger side menu.
    Covers: logout and navigation options.
    """

    # ── Locators ──────────────────────────────────────────────────────────────
    BURGER_MENU_BTN = (By.ID, "react-burger-menu-btn")
    CLOSE_MENU_BTN  = (By.ID, "react-burger-cross-btn")
    LOGOUT_LINK     = (By.ID, "logout_sidebar_link")
    ALL_ITEMS_LINK  = (By.ID, "inventory_sidebar_link")
    RESET_APP_LINK  = (By.ID, "reset_sidebar_link")
    MENU_SIDEBAR    = (By.CSS_SELECTOR, ".bm-menu-wrap")

    # ── Actions ───────────────────────────────────────────────────────────────
    def open_menu(self):
        self._click(self.BURGER_MENU_BTN)
        # Wait for menu animation to complete
        self.wait.until(
            EC.text_to_be_present_in_element_attribute(
                self.MENU_SIDEBAR, "aria-hidden", "false"
            )
        )

    def close_menu(self):
        self._click(self.CLOSE_MENU_BTN)

    def logout(self):
        from pages.login_page import LoginPage
        self.open_menu()
        self._click(self.LOGOUT_LINK)
        return LoginPage(self.driver)

    def go_to_all_items(self):
        from pages.inventory_page import InventoryPage
        self.open_menu()
        self._click(self.ALL_ITEMS_LINK)
        return InventoryPage(self.driver)

    def reset_app_state(self):
        self.open_menu()
        self._click(self.RESET_APP_LINK)

    # ── Assertions ────────────────────────────────────────────────────────────
    def is_menu_open(self):
        try:
            attr = self.driver.find_element(*self.MENU_SIDEBAR).get_attribute("aria-hidden")
            return attr == "false"
        except Exception:
            return False
