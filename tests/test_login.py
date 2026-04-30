import pytest
from conftest import STANDARD_USER, LOCKED_USER, VALID_PASSWORD, INVALID_PASSWORD


class TestLogin:
    """Verifies all login scenarios on SauceDemo."""

    def test_valid_login(self, login_page):
        """Successful login with valid standard_user credentials."""
        inventory_page = login_page.login(STANDARD_USER, VALID_PASSWORD)

        assert inventory_page.is_on_inventory_page(), \
            "Should be redirected to inventory page after successful login"
        assert inventory_page.get_page_title() == "Products", \
            "Page title should be 'Products'"

    def test_invalid_password(self, login_page):
        """Login fails with an incorrect password."""
        login_page.enter_username(STANDARD_USER)
        login_page.enter_password(INVALID_PASSWORD)
        login_page.click_login()

        assert login_page.is_error_displayed(), \
            "Error message should be displayed for invalid password"
        assert "Username and password do not match" in login_page.get_error_message(), \
            "Error text should indicate a credential mismatch"

    def test_empty_username(self, login_page):
        """Login fails when the username field is left empty."""
        login_page.enter_password(VALID_PASSWORD)
        login_page.click_login()

        assert login_page.is_error_displayed(), \
            "Error message should appear for empty username"
        assert "Username is required" in login_page.get_error_message(), \
            "Error should mention that username is required"

    def test_empty_password(self, login_page):
        """Login fails when the password field is left empty."""
        login_page.enter_username(STANDARD_USER)
        login_page.click_login()

        assert login_page.is_error_displayed(), \
            "Error message should appear for empty password"
        assert "Password is required" in login_page.get_error_message(), \
            "Error should mention that password is required"

    def test_locked_out_user(self, login_page):
        """Locked-out user sees a specific error message."""
        login_page.login(LOCKED_USER, VALID_PASSWORD)

        assert login_page.is_error_displayed(), \
            "Locked user should see an error message"
        assert "locked out" in login_page.get_error_message(), \
            "Error should indicate the user is locked out"
