"""
Base Page Object Model class
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from config.config import Config


class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
    
    def navigate_to(self, url):
        """Navigate to a URL"""
        self.driver.get(url)
    
    def find_element(self, locator_type, locator_value):
        """Find a single element"""
        try:
            element = self.wait.until(
                EC.presence_of_element_located((locator_type, locator_value))
            )
            return element
        except TimeoutException:
            return None
    
    def find_elements(self, locator_type, locator_value):
        """Find multiple elements"""
        try:
            elements = self.wait.until(
                EC.presence_of_all_elements_located((locator_type, locator_value))
            )
            return elements
        except TimeoutException:
            return []
    
    def click_element(self, locator_type, locator_value):
        """Click an element"""
        element = self.wait.until(
            EC.element_to_be_clickable((locator_type, locator_value))
        )
        element.click()
    
    def enter_text(self, locator_type, locator_value, text):
        """Enter text into an input field"""
        element = self.find_element(locator_type, locator_value)
        if element:
            element.clear()
            element.send_keys(text)
    
    def get_text(self, locator_type, locator_value):
        """Get text from an element"""
        element = self.find_element(locator_type, locator_value)
        return element.text if element else ""
    
    def is_element_displayed(self, locator_type, locator_value):
        """Check if element is displayed"""
        try:
            element = self.find_element(locator_type, locator_value)
            return element is not None and element.is_displayed()
        except:
            return False
    
    def wait_for_element_visible(self, locator_type, locator_value, timeout=None):
        """Wait for element to be visible"""
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.visibility_of_element_located((locator_type, locator_value)))

