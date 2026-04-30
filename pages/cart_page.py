from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for /cart.html
    Covers: viewing cart items, removing items, and proceeding to checkout.
    """

    # ── Locators ──────────────────────────────────────────────────────────────
    PAGE_TITLE       = (By.CSS_SELECTOR, ".title")
    CART_ITEMS       = (By.CSS_SELECTOR, ".cart_item")
    CART_ITEM_NAMES  = (By.CSS_SELECTOR, ".inventory_item_name")
    REMOVE_BUTTONS   = (By.CSS_SELECTOR, "[data-test^='remove']")
    CHECKOUT_BUTTON  = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    # ── Actions ───────────────────────────────────────────────────────────────
    def proceed_to_checkout(self):
        from pages.checkout_page import CheckoutPage
        self._click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)

    def continue_shopping(self):
        from pages.inventory_page import InventoryPage
        self._click(self.CONTINUE_SHOPPING)
        return InventoryPage(self.driver)

    def remove_item_by_index(self, index: int):
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        buttons[index].click()

    def remove_first_item(self):
        self.remove_item_by_index(0)

    # ── Assertions / Getters ──────────────────────────────────────────────────
    def get_page_title(self):
        return self._get_text(self.PAGE_TITLE)

    def get_cart_item_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_cart_item_names(self):
        return [el.text for el in self.driver.find_elements(*self.CART_ITEM_NAMES)]

    def is_cart_empty(self):
        return self.get_cart_item_count() == 0

    def is_on_cart_page(self):
        return "cart" in self.driver.current_url
