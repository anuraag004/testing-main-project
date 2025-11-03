"""
PIM (Personal Information Management) Page Object Model
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class PIMPage(BasePage):
    """Page Object for PIM module"""
    
    # Locators
    ADD_EMPLOYEE_BUTTON = (By.XPATH, "//button[contains(text(), 'Add')]")
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    MIDDLE_NAME_INPUT = (By.NAME, "middleName")
    LAST_NAME_INPUT = (By.NAME, "lastName")
    EMPLOYEE_ID_INPUT = (By.CSS_SELECTOR, "input[class*='oxd-input']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".oxd-toast-content-text")
    EMPLOYEE_LIST_MENU = (By.XPATH, "//a[text()='Employee List']")
    SEARCH_EMPLOYEE_NAME = (By.XPATH, "//label[text()='Employee Name']/ancestor::div[2]//input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button[class*='oxd-button--label-danger']")
    CONFIRM_DELETE_BUTTON = (By.CSS_SELECTOR, "button[class*='oxd-button--label-danger']")
    EDIT_BUTTON = (By.CSS_SELECTOR, "button[class*='oxd-icon-button--edit']")
    PERSONAL_DETAILS_TAB = (By.XPATH, "//a[text()='Personal Details']")
    NICKNAME_INPUT = (By.XPATH, "//label[text()='Nickname']/ancestor::div[2]//input")
    
    def click_add_employee(self):
        """Click Add Employee button"""
        self.click_element(*self.ADD_EMPLOYEE_BUTTON)
    
    def enter_first_name(self, first_name):
        """Enter first name"""
        self.enter_text(*self.FIRST_NAME_INPUT, first_name)
    
    def enter_middle_name(self, middle_name):
        """Enter middle name"""
        self.enter_text(*self.MIDDLE_NAME_INPUT, middle_name)
    
    def enter_last_name(self, last_name):
        """Enter last name"""
        self.enter_text(*self.LAST_NAME_INPUT, last_name)
    
    def enter_employee_id(self, employee_id):
        """Enter employee ID"""
        # Employee ID input might need special handling
        time.sleep(1)
        elements = self.find_elements(By.CSS_SELECTOR, "input[class*='oxd-input']")
        for element in elements:
            if element.get_attribute("value") == "" or element.get_attribute("placeholder") == "":
                element.clear()
                element.send_keys(employee_id)
                break
    
    def click_save(self):
        """Click save button"""
        self.click_element(*self.SAVE_BUTTON)
        time.sleep(2)
    
    def add_employee(self, first_name, middle_name, last_name, employee_id=None):
        """Add a new employee"""
        self.click_add_employee()
        self.enter_first_name(first_name)
        if middle_name:
            self.enter_middle_name(middle_name)
        self.enter_last_name(last_name)
        if employee_id:
            self.enter_employee_id(employee_id)
        self.click_save()
    
    def get_success_message(self):
        """Get success message"""
        return self.get_text(*self.SUCCESS_MESSAGE)
    
    def navigate_to_employee_list(self):
        """Navigate to Employee List"""
        self.click_element(*self.EMPLOYEE_LIST_MENU)
    
    def search_employee(self, employee_name):
        """Search for an employee"""
        self.navigate_to_employee_list()
        time.sleep(2)
        self.enter_text(*self.SEARCH_EMPLOYEE_NAME, employee_name)
        time.sleep(2)
        self.click_element(*self.SEARCH_BUTTON)
        time.sleep(2)
    
    def delete_employee(self, employee_name):
        """Delete an employee"""
        self.search_employee(employee_name)
        time.sleep(2)
        try:
            self.click_element(*self.DELETE_BUTTON)
            time.sleep(1)
            self.click_element(*self.CONFIRM_DELETE_BUTTON)
            time.sleep(2)
        except:
            pass
    
    def edit_employee(self, employee_name):
        """Edit an employee"""
        self.search_employee(employee_name)
        time.sleep(2)
        self.click_element(*self.EDIT_BUTTON)
        time.sleep(2)

