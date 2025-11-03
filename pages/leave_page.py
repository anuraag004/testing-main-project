"""
Leave Page Object Model
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class LeavePage(BasePage):
    """Page Object for Leave module"""
    
    # Locators
    APPLY_LEAVE_MENU = (By.XPATH, "//a[text()='Apply']")
    MY_LEAVE_MENU = (By.XPATH, "//a[text()='My Leave']")
    ENTITLEMENTS_MENU = (By.XPATH, "//span[text()='Entitlements']")
    ADD_ENTITLEMENT_MENU = (By.XPATH, "//a[text()='Add Entitlements']")
    LEAVE_TYPE_DROPDOWN = (By.CSS_SELECTOR, "div[class*='oxd-select-text']")
    LEAVE_TYPE_OPTION = (By.XPATH, "//span[text()='US - Personal']")
    FROM_DATE_INPUT = (By.XPATH, "//label[text()='From Date']/ancestor::div[2]//input")
    TO_DATE_INPUT = (By.XPATH, "//label[text()='To Date']/ancestor::div[2]//input")
    COMMENT_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='comment']")
    APPLY_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".oxd-toast-content-text")
    LEAVE_LIST_MENU = (By.XPATH, "//a[text()='Leave List']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    
    def navigate_to_apply_leave(self):
        """Navigate to Apply Leave"""
        self.click_element(*self.APPLY_LEAVE_MENU)
        time.sleep(2)
    
    def navigate_to_my_leave(self):
        """Navigate to My Leave"""
        self.click_element(*self.MY_LEAVE_MENU)
        time.sleep(2)
    
    def navigate_to_leave_list(self):
        """Navigate to Leave List"""
        self.click_element(*self.LEAVE_LIST_MENU)
        time.sleep(2)
    
    def navigate_to_add_entitlements(self):
        """Navigate to Add Entitlements"""
        self.click_element(*self.ENTITLEMENTS_MENU)
        time.sleep(1)
        self.click_element(*self.ADD_ENTITLEMENT_MENU)
        time.sleep(2)
    
    def select_leave_type(self, leave_type="US - Personal"):
        """Select leave type"""
        try:
            self.click_element(*self.LEAVE_TYPE_DROPDOWN)
            time.sleep(1)
            leave_option = (By.XPATH, f"//span[text()='{leave_type}']")
            self.click_element(*leave_option)
            time.sleep(1)
        except:
            pass
    
    def enter_from_date(self, date):
        """Enter from date"""
        self.enter_text(*self.FROM_DATE_INPUT, date)
    
    def enter_to_date(self, date):
        """Enter to date"""
        self.enter_text(*self.TO_DATE_INPUT, date)
    
    def enter_comment(self, comment):
        """Enter comment"""
        self.enter_text(*self.COMMENT_INPUT, comment)
    
    def click_apply(self):
        """Click apply button"""
        self.click_element(*self.APPLY_BUTTON)
        time.sleep(2)
    
    def apply_leave(self, leave_type, from_date, to_date, comment=""):
        """Apply for leave"""
        self.navigate_to_apply_leave()
        self.select_leave_type(leave_type)
        self.enter_from_date(from_date)
        self.enter_to_date(to_date)
        if comment:
            self.enter_comment(comment)
        self.click_apply()
    
    def get_success_message(self):
        """Get success message"""
        return self.get_text(*self.SUCCESS_MESSAGE)
    
    def search_leave(self):
        """Search leave"""
        self.click_element(*self.SEARCH_BUTTON)
        time.sleep(2)

