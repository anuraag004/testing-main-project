"""
Test data for OrangeHRM test cases
"""
import random
import string

class TestData:
    """Test data constants and generators"""
    
    # Authentication
    VALID_USERNAME = "Admin"
    VALID_PASSWORD = "admin123"
    INVALID_USERNAME = "invalid_user"
    INVALID_PASSWORD = "invalid_pass"
    BLANK_USERNAME = ""
    BLANK_PASSWORD = ""
    
    # PIM Test Data
    @staticmethod
    def generate_random_name():
        """Generate random first/last name"""
        return ''.join(random.choices(string.ascii_letters, k=8)).capitalize()
    
    @staticmethod
    def generate_random_employee_id():
        """Generate random employee ID"""
        return ''.join(random.choices(string.digits, k=6))
    
    # Leave Test Data
    LEAVE_TYPES = ["US - Personal", "US - Vacation", "US - Sick"]
    LEAVE_PERIODS = ["2024-01-01 to 2024-12-31"]
    
    # Recruitment Test Data
    @staticmethod
    def generate_random_email():
        """Generate random email"""
        return f"test{random.randint(1000, 9999)}@example.com"
    
    VACANCY_NAMES = ["Senior QA Engineer", "Junior Developer", "HR Manager"]
    JOB_TITLES = ["QA Engineer", "Software Developer", "HR Manager"]
    
    # Common test data
    COMMENTS = "Test comment for automation"
    NOTES = "Automated test notes"

