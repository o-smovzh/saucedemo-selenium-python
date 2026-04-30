from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

DEFAULT_TIMEOUT = 10


class BasePage:
    """Parent class for all Page Objects.
    Provides common WebDriver utilities with explicit waits.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def _wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def _click(self, locator):
        self._wait_for_clickable(locator).click()

    def _type(self, locator, text):
        element = self._wait_for_visible(locator)
        element.clear()
        element.send_keys(text)

    def _get_text(self, locator):
        return self._wait_for_visible(locator).text

    def _is_displayed(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except (NoSuchElementException, Exception):
            return False
