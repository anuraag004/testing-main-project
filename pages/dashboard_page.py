"""
Dashboard Page Object Model
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class DashboardPage(BasePage):
    """Page Object for Dashboard page"""
    
    # Locators
    DASHBOARD_TITLE = (By.CSS_SELECTOR, ".oxd-topbar-header-breadcrumb")
    PIM_MENU = (By.XPATH, "//span[text()='PIM']")
    LEAVE_MENU = (By.XPATH, "//span[text()='Leave']")
    RECRUITMENT_MENU = (By.XPATH, "//span[text()='Recruitment']")
    USER_DROPDOWN = (By.CSS_SELECTOR, ".oxd-userdropdown-tab")
    LOGOUT_BUTTON = (By.XPATH, "//a[text()='Logout']")
    
    def navigate_to_pim(self):
        """Navigate to PIM module"""
        self.click_element(*self.PIM_MENU)
    
    def navigate_to_leave(self):
        """Navigate to Leave module"""
        self.click_element(*self.LEAVE_MENU)
    
    def navigate_to_recruitment(self):
        """Navigate to Recruitment module"""
        self.click_element(*self.RECRUITMENT_MENU)
    
    def logout(self):
        """Logout from application"""
        self.click_element(*self.USER_DROPDOWN)
        self.click_element(*self.LOGOUT_BUTTON)
    
    def is_dashboard_loaded(self):
        """Check if dashboard is loaded"""
        return self.is_element_displayed(*self.DASHBOARD_TITLE)

