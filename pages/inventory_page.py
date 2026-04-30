from enum import Enum
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class SortOption(Enum):
    NAME_AZ        = "az"
    NAME_ZA        = "za"
    PRICE_LOW_HIGH = "lohi"
    PRICE_HIGH_LOW = "hilo"


class InventoryPage(BasePage):
    """Page Object for /inventory.html
    Covers: product listing, sorting, and adding items to cart.
    """

    # ── Locators ──────────────────────────────────────────────────────────────
    PAGE_TITLE       = (By.CSS_SELECTOR, ".title")
    SORT_DROPDOWN    = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    PRODUCT_NAMES    = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICES   = (By.CSS_SELECTOR, ".inventory_item_price")
    ADD_TO_CART_BTNS = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    CART_BADGE       = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_ICON        = (By.CSS_SELECTOR, ".shopping_cart_link")

    # ── Actions ───────────────────────────────────────────────────────────────
    def sort_by(self, option: SortOption):
        dropdown = self._wait_for_visible(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(option.value)

    def add_item_to_cart_by_index(self, index: int):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BTNS)
        buttons[index].click()

    def add_first_item_to_cart(self):
        self.add_item_to_cart_by_index(0)

    def go_to_cart(self):
        from pages.cart_page import CartPage
        self._click(self.CART_ICON)
        return CartPage(self.driver)

    # ── Assertions / Getters ──────────────────────────────────────────────────
    def get_page_title(self):
        return self._get_text(self.PAGE_TITLE)

    def get_product_names(self):
        return [el.text for el in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def get_product_prices(self):
        return [
            float(el.text.replace("$", ""))
            for el in self.driver.find_elements(*self.PRODUCT_PRICES)
        ]

    def get_cart_badge_count(self):
        if not self._is_displayed(self.CART_BADGE):
            return 0
        return int(self._get_text(self.CART_BADGE))

    def is_on_inventory_page(self):
        return "inventory" in self.driver.current_url
