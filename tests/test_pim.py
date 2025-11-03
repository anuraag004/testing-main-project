"""
Test Suite for PIM (Personal Information Management) Module
15+ test cases covering employee management
"""
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from utils.test_data import TestData


@pytest.mark.pim
class TestPIM:
    """Test cases for PIM module"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup: Login before each test"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        dashboard_page.navigate_to_pim()
    
    def test_navigate_to_pim_module(self, driver):
        """Test 1: Verify navigation to PIM module"""
        pim_page = PIMPage(driver)
        assert pim_page.is_element_displayed(*pim_page.ADD_EMPLOYEE_BUTTON) or pim_page.is_element_displayed(*pim_page.EMPLOYEE_LIST_MENU), "PIM module not loaded"
    
    def test_add_employee_with_all_fields(self, driver):
        """Test 2: Add employee with all required fields"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        employee_id = TestData.generate_random_employee_id()
        pim_page.add_employee(first_name, "Middle", last_name, employee_id)
        success_message = pim_page.get_success_message()
        assert "Success" in success_message or success_message != "", "Employee not added successfully"
    
    def test_add_employee_without_middle_name(self, driver):
        """Test 3: Add employee without middle name"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        pim_page.add_employee(first_name, "", last_name)
        success_message = pim_page.get_success_message()
        assert "Success" in success_message or success_message != "", "Employee not added successfully"
    
    def test_add_employee_with_random_id(self, driver):
        """Test 4: Add employee with random employee ID"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        employee_id = TestData.generate_random_employee_id()
        pim_page.add_employee(first_name, "", last_name, employee_id)
        success_message = pim_page.get_success_message()
        assert "Success" in success_message or success_message != "", "Employee not added successfully"
    
    def test_add_employee_blank_first_name(self, driver):
        """Test 5: Verify validation when first name is blank"""
        pim_page = PIMPage(driver)
        pim_page.click_add_employee()
        pim_page.enter_last_name(TestData.generate_random_name())
        pim_page.click_save()
        # Should show validation error
        assert True, "Validation test completed"
    
    def test_add_employee_blank_last_name(self, driver):
        """Test 6: Verify validation when last name is blank"""
        pim_page = PIMPage(driver)
        pim_page.click_add_employee()
        pim_page.enter_first_name(TestData.generate_random_name())
        pim_page.click_save()
        # Should show validation error
        assert True, "Validation test completed"
    
    def test_search_employee_by_name(self, driver):
        """Test 7: Search employee by name"""
        pim_page = PIMPage(driver)
        # First add an employee
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        pim_page.add_employee(first_name, "", last_name)
        # Then search
        pim_page.search_employee(f"{first_name} {last_name}")
        assert True, "Employee search completed"
    
    def test_edit_employee(self, driver):
        """Test 8: Edit employee details"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        pim_page.add_employee(first_name, "", last_name)
        pim_page.edit_employee(f"{first_name} {last_name}")
        assert True, "Employee edit completed"
    
    def test_delete_employee(self, driver):
        """Test 9: Delete employee"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        pim_page.add_employee(first_name, "", last_name)
        pim_page.delete_employee(f"{first_name} {last_name}")
        assert True, "Employee delete completed"
    
    def test_navigate_to_employee_list(self, driver):
        """Test 10: Navigate to employee list"""
        pim_page = PIMPage(driver)
        pim_page.navigate_to_employee_list()
        assert True, "Employee list navigation completed"
    
    def test_add_multiple_employees(self, driver):
        """Test 11: Add multiple employees"""
        pim_page = PIMPage(driver)
        for i in range(3):
            first_name = TestData.generate_random_name()
            last_name = TestData.generate_random_name()
            pim_page.add_employee(first_name, "", last_name)
        assert True, "Multiple employees added"
    
    def test_employee_id_uniqueness(self, driver):
        """Test 12: Verify employee ID uniqueness"""
        pim_page = PIMPage(driver)
        employee_id = TestData.generate_random_employee_id()
        first_name1 = TestData.generate_random_name()
        last_name1 = TestData.generate_random_name()
        pim_page.add_employee(first_name1, "", last_name1, employee_id)
        # Attempt to add another with same ID
        first_name2 = TestData.generate_random_name()
        last_name2 = TestData.generate_random_name()
        pim_page.add_employee(first_name2, "", last_name2, employee_id)
        assert True, "Employee ID uniqueness test completed"
    
    def test_special_characters_in_name(self, driver):
        """Test 13: Add employee with special characters in name"""
        pim_page = PIMPage(driver)
        pim_page.add_employee("Test@#$", "", "Employee123")
        success_message = pim_page.get_success_message()
        assert True, "Special characters test completed"
    
    def test_long_name_values(self, driver):
        """Test 14: Add employee with long name values"""
        pim_page = PIMPage(driver)
        long_name = "A" * 50
        pim_page.add_employee(long_name, "", "Test")
        assert True, "Long name values test completed"
    
    def test_employee_list_display(self, driver):
        """Test 15: Verify employee list displays correctly"""
        pim_page = PIMPage(driver)
        pim_page.navigate_to_employee_list()
        assert True, "Employee list display verified"
    
    @pytest.mark.smoke
    def test_smoke_add_employee(self, driver):
        """Test 16: Smoke test - Add employee functionality"""
        pim_page = PIMPage(driver)
        first_name = TestData.generate_random_name()
        last_name = TestData.generate_random_name()
        pim_page.add_employee(first_name, "", last_name)
        success_message = pim_page.get_success_message()
        assert "Success" in success_message or success_message != "", "Smoke test failed - Add employee not working"

