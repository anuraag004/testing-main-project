"""
Login Page Object Model
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class LoginPage(BasePage):
    """Page Object for Login page"""
    
    # Locators
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".oxd-alert-content-text")
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, ".oxd-text--orangehrm-forgot-password")
    DASHBOARD_TITLE = (By.CSS_SELECTOR, ".oxd-topbar-header-breadcrumb")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    def enter_username(self, username):
        """Enter username"""
        self.enter_text(*self.USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """Enter password"""
        self.enter_text(*self.PASSWORD_INPUT, password)
    
    def click_login(self):
        """Click login button"""
        self.click_element(*self.LOGIN_BUTTON)
    
    def login(self, username, password):
        """Perform complete login"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_error_message(self):
        """Get error message text"""
        return self.get_text(*self.ERROR_MESSAGE)
    
    def is_login_successful(self):
        """Check if login was successful"""
        return self.is_element_displayed(*self.DASHBOARD_TITLE)
    
    def click_forgot_password(self):
        """Click forgot password link"""
        self.click_element(*self.FORGOT_PASSWORD_LINK)

