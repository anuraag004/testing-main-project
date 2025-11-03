"""
Recruitment Page Object Model
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class RecruitmentPage(BasePage):
    """Page Object for Recruitment module"""
    
    # Locators
    CANDIDATES_MENU = (By.XPATH, "//a[text()='Candidates']")
    VACANCIES_MENU = (By.XPATH, "//a[text()='Vacancies']")
    ADD_BUTTON = (By.XPATH, "//button[contains(text(), 'Add')]")
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    MIDDLE_NAME_INPUT = (By.NAME, "middleName")
    LAST_NAME_INPUT = (By.NAME, "lastName")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/ancestor::div[2]//input")
    VACANCY_DROPDOWN = (By.CSS_SELECTOR, "div[class*='oxd-select-text']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".oxd-toast-content-text")
    SEARCH_CANDIDATE_NAME = (By.XPATH, "//label[text()='Candidate Name']/ancestor::div[2]//input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button[class*='oxd-button--label-danger']")
    CONFIRM_DELETE_BUTTON = (By.CSS_SELECTOR, "button[class*='oxd-button--label-danger']")
    
    def navigate_to_candidates(self):
        """Navigate to Candidates"""
        self.click_element(*self.CANDIDATES_MENU)
        time.sleep(2)
    
    def navigate_to_vacancies(self):
        """Navigate to Vacancies"""
        self.click_element(*self.VACANCIES_MENU)
        time.sleep(2)
    
    def click_add_candidate(self):
        """Click Add Candidate button"""
        self.navigate_to_candidates()
        self.click_element(*self.ADD_BUTTON)
        time.sleep(2)
    
    def enter_candidate_first_name(self, first_name):
        """Enter candidate first name"""
        self.enter_text(*self.FIRST_NAME_INPUT, first_name)
    
    def enter_candidate_middle_name(self, middle_name):
        """Enter candidate middle name"""
        self.enter_text(*self.MIDDLE_NAME_INPUT, middle_name)
    
    def enter_candidate_last_name(self, last_name):
        """Enter candidate last name"""
        self.enter_text(*self.LAST_NAME_INPUT, last_name)
    
    def enter_candidate_email(self, email):
        """Enter candidate email"""
        self.enter_text(*self.EMAIL_INPUT, email)
    
    def select_vacancy(self, vacancy_name):
        """Select vacancy"""
        try:
            self.click_element(*self.VACANCY_DROPDOWN)
            time.sleep(1)
            vacancy_option = (By.XPATH, f"//span[text()='{vacancy_name}']")
            self.click_element(*vacancy_option)
            time.sleep(1)
        except:
            pass
    
    def click_save(self):
        """Click save button"""
        self.click_element(*self.SAVE_BUTTON)
        time.sleep(2)
    
    def add_candidate(self, first_name, middle_name, last_name, email, vacancy=None):
        """Add a new candidate"""
        self.click_add_candidate()
        self.enter_candidate_first_name(first_name)
        if middle_name:
            self.enter_candidate_middle_name(middle_name)
        self.enter_candidate_last_name(last_name)
        self.enter_candidate_email(email)
        if vacancy:
            self.select_vacancy(vacancy)
        self.click_save()
    
    def get_success_message(self):
        """Get success message"""
        return self.get_text(*self.SUCCESS_MESSAGE)
    
    def search_candidate(self, candidate_name):
        """Search for a candidate"""
        self.navigate_to_candidates()
        time.sleep(2)
        self.enter_text(*self.SEARCH_CANDIDATE_NAME, candidate_name)
        time.sleep(2)
        self.click_element(*self.SEARCH_BUTTON)
        time.sleep(2)
    
    def delete_candidate(self, candidate_name):
        """Delete a candidate"""
        self.search_candidate(candidate_name)
        time.sleep(2)
        try:
            self.click_element(*self.DELETE_BUTTON)
            time.sleep(1)
            self.click_element(*self.CONFIRM_DELETE_BUTTON)
            time.sleep(2)
        except:
            pass

