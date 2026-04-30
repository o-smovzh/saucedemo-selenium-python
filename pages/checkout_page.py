from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object for /checkout-step-one.html, /checkout-step-two.html,
    and /checkout-complete.html
    """

    # ── Step One Locators ─────────────────────────────────────────────────────
    FIRST_NAME_INPUT  = (By.ID, "first-name")
    LAST_NAME_INPUT   = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON   = (By.ID, "continue")
    ERROR_MESSAGE     = (By.CSS_SELECTOR, "[data-test='error']")

    # ── Step Two Locators ─────────────────────────────────────────────────────
    FINISH_BUTTON  = (By.ID, "finish")
    ITEM_TOTAL     = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TOTAL_LABEL    = (By.CSS_SELECTOR, ".summary_total_label")

    # ── Confirmation Locators ─────────────────────────────────────────────────
    CONFIRMATION_HEADER = (By.CSS_SELECTOR, ".complete-header")
    BACK_HOME_BUTTON    = (By.ID, "back-to-products")

    # ── Step One Actions ──────────────────────────────────────────────────────
    def enter_first_name(self, first_name):
        self._type(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name):
        self._type(self.LAST_NAME_INPUT, last_name)

    def enter_postal_code(self, postal_code):
        self._type(self.POSTAL_CODE_INPUT, postal_code)

    def click_continue(self):
        self._click(self.CONTINUE_BUTTON)

    def fill_checkout_info(self, first_name, last_name, postal_code):
        """Fill in all checkout fields and proceed to order summary."""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
        self.click_continue()

    # ── Step Two Actions ──────────────────────────────────────────────────────
    def click_finish(self):
        self._click(self.FINISH_BUTTON)

    def back_to_products(self):
        from pages.inventory_page import InventoryPage
        self._click(self.BACK_HOME_BUTTON)
        return InventoryPage(self.driver)

    # ── Assertions / Getters ──────────────────────────────────────────────────
    def is_error_displayed(self):
        return self._is_displayed(self.ERROR_MESSAGE)

    def get_error_message(self):
        return self._get_text(self.ERROR_MESSAGE)

    def get_order_total(self):
        return self._get_text(self.TOTAL_LABEL)

    def get_confirmation_message(self):
        return self._get_text(self.CONFIRMATION_HEADER)

    def is_order_confirmed(self):
        return (
            self._is_displayed(self.CONFIRMATION_HEADER)
            and "thank you" in self.get_confirmation_message().lower()
        )

    def is_on_checkout_step_one(self):
        return "checkout-step-one" in self.driver.current_url

    def is_on_checkout_step_two(self):
        return "checkout-step-two" in self.driver.current_url

    def is_on_confirmation_page(self):
        return "checkout-complete" in self.driver.current_url
