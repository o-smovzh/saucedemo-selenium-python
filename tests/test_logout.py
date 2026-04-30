import pytest
from pages.menu_page import MenuPage


class TestLogout:
    """Verifies logout behaviour via the burger menu."""

    def test_burger_menu_opens(self, inventory_page):
        """Burger menu becomes visible after clicking the menu button."""
        menu = MenuPage(inventory_page.driver)
        menu.open_menu()

        assert menu.is_menu_open(), \
            "Burger menu should be visible after clicking the menu button"

    def test_logout_redirects_to_login(self, inventory_page):
        """Logout redirects the user back to the login page."""
        menu = MenuPage(inventory_page.driver)
        login_page = menu.logout()

        assert login_page.is_on_login_page(), \
            "Should be redirected to the login page after logout"

    def test_cannot_access_inventory_after_logout(self, inventory_page):
        """Accessing inventory after logout redirects back to login."""
        menu = MenuPage(inventory_page.driver)
        menu.logout()

        # Attempt direct navigation to inventory
        inventory_page.driver.get("https://www.saucedemo.com/inventory.html")

        from pages.login_page import LoginPage
        login_page = LoginPage(inventory_page.driver)
        assert login_page.is_on_login_page(), \
            "Accessing inventory after logout should redirect to login page"

    def test_re_login_after_logout(self, inventory_page):
        """Re-login after logout succeeds and lands on inventory."""
        from conftest import STANDARD_USER, VALID_PASSWORD
        menu = MenuPage(inventory_page.driver)
        login_page = menu.logout()

        new_inventory = login_page.login(STANDARD_USER, VALID_PASSWORD)
        assert new_inventory.is_on_inventory_page(), \
            "Re-login after logout should succeed and land on inventory page"
