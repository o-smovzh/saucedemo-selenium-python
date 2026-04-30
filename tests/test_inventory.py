import pytest
from pages.inventory_page import SortOption


class TestInventory:
    """Verifies product listing, sorting, and cart badge behaviour."""

    def test_inventory_page_loads(self, inventory_page):
        """Inventory page loads with the Products title and exactly 6 items."""
        assert inventory_page.get_page_title() == "Products", \
            "Page title should be 'Products'"
        assert len(inventory_page.get_product_names()) == 6, \
            "There should be exactly 6 products listed"

    def test_sort_by_name_az(self, inventory_page):
        """Products are sorted alphabetically A→Z."""
        inventory_page.sort_by(SortOption.NAME_AZ)
        names = inventory_page.get_product_names()
        assert names == sorted(names), \
            "Products should be sorted alphabetically A→Z"

    def test_sort_by_name_za(self, inventory_page):
        """Products are sorted alphabetically Z→A."""
        inventory_page.sort_by(SortOption.NAME_ZA)
        names = inventory_page.get_product_names()
        assert names == sorted(names, reverse=True), \
            "Products should be sorted alphabetically Z→A"

    def test_sort_by_price_low_high(self, inventory_page):
        """Products are sorted by price from lowest to highest."""
        inventory_page.sort_by(SortOption.PRICE_LOW_HIGH)
        prices = inventory_page.get_product_prices()
        assert all(prices[i] <= prices[i + 1] for i in range(len(prices) - 1)), \
            "Prices should be in ascending order"

    def test_sort_by_price_high_low(self, inventory_page):
        """Products are sorted by price from highest to lowest."""
        inventory_page.sort_by(SortOption.PRICE_HIGH_LOW)
        prices = inventory_page.get_product_prices()
        assert all(prices[i] >= prices[i + 1] for i in range(len(prices) - 1)), \
            "Prices should be in descending order"

    def test_add_item_updates_cart_badge(self, inventory_page):
        """Cart badge increments when an item is added."""
        assert inventory_page.get_cart_badge_count() == 0, \
            "Cart badge should be 0 initially"

        inventory_page.add_first_item_to_cart()

        assert inventory_page.get_cart_badge_count() == 1, \
            "Cart badge should show 1 after adding one item"

    def test_add_multiple_items_to_cart(self, inventory_page):
        """Cart badge reflects multiple added items."""
        inventory_page.add_item_to_cart_by_index(0)
        inventory_page.add_item_to_cart_by_index(1)
        inventory_page.add_item_to_cart_by_index(2)

        assert inventory_page.get_cart_badge_count() == 3, \
            "Cart badge should show 3 after adding three items"
