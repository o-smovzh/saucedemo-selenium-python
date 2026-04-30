import pytest


class TestCart:
    """Verifies cart operations."""

    def test_cart_contains_added_item(self, inventory_with_item):
        """Cart page shows the item that was added."""
        cart_page = inventory_with_item.go_to_cart()

        assert cart_page.is_on_cart_page(), \
            "Should navigate to the cart page"
        assert cart_page.get_cart_item_count() == 1, \
            "Cart should contain 1 item"

    def test_remove_item_from_cart(self, inventory_with_item):
        """Item can be removed from the cart."""
        cart_page = inventory_with_item.go_to_cart()
        cart_page.remove_first_item()

        assert cart_page.is_cart_empty(), \
            "Cart should be empty after removing the only item"

    def test_continue_shopping_returns_to_inventory(self, inventory_with_item):
        """'Continue Shopping' returns the user to the inventory page."""
        cart_page = inventory_with_item.go_to_cart()
        back = cart_page.continue_shopping()

        assert back.is_on_inventory_page(), \
            "Should return to inventory page on 'Continue Shopping'"


class TestCheckout:
    """Verifies the checkout flow."""

    def test_proceed_to_checkout(self, inventory_with_item):
        """Clicking Checkout navigates to step one."""
        cart_page = inventory_with_item.go_to_cart()
        checkout_page = cart_page.proceed_to_checkout()

        assert checkout_page.is_on_checkout_step_one(), \
            "Should be on checkout step one page"

    def test_checkout_missing_first_name(self, inventory_with_item):
        """Checkout fails when first name is omitted."""
        cart_page = inventory_with_item.go_to_cart()
        checkout_page = cart_page.proceed_to_checkout()

        checkout_page.enter_last_name("Doe")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()

        assert checkout_page.is_error_displayed(), \
            "Error should appear when first name is missing"
        assert "First Name" in checkout_page.get_error_message(), \
            "Error should mention First Name"

    def test_checkout_missing_postal_code(self, inventory_with_item):
        """Checkout fails when postal code is omitted."""
        cart_page = inventory_with_item.go_to_cart()
        checkout_page = cart_page.proceed_to_checkout()

        checkout_page.enter_first_name("Jane")
        checkout_page.enter_last_name("Doe")
        checkout_page.click_continue()

        assert checkout_page.is_error_displayed(), \
            "Error should appear when postal code is missing"
        assert "Postal Code" in checkout_page.get_error_message(), \
            "Error should mention Postal Code"

    def test_successful_end_to_end_checkout(self, inventory_with_item):
        """Complete checkout flow ends with an order confirmation."""
        cart_page = inventory_with_item.go_to_cart()
        checkout_page = cart_page.proceed_to_checkout()

        # Step 1: fill in info
        checkout_page.fill_checkout_info("Jane", "Doe", "60061")

        assert checkout_page.is_on_checkout_step_two(), \
            "Should advance to order summary page"

        # Step 2: finish
        checkout_page.click_finish()

        assert checkout_page.is_on_confirmation_page(), \
            "Should reach order confirmation page"
        assert checkout_page.is_order_confirmed(), \
            "Order confirmation message should contain 'Thank you'"
