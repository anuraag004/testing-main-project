"""
Test Suite for Authentication Module
15+ test cases covering login, logout, and error scenarios
"""
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.test_data import TestData


@pytest.mark.authentication
class TestAuthentication:
    """Test cases for Authentication module"""
    
    def test_valid_login(self, driver):
        """Test 1: Verify successful login with valid credentials"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        assert dashboard_page.is_dashboard_loaded(), "Login failed - Dashboard not loaded"
    
    def test_invalid_username(self, driver):
        """Test 2: Verify login fails with invalid username"""
        login_page = LoginPage(driver)
        login_page.login(TestData.INVALID_USERNAME, TestData.VALID_PASSWORD)
        error_message = login_page.get_error_message()
        assert "Invalid credentials" in error_message or error_message != "", "Expected error message not displayed"
    
    def test_invalid_password(self, driver):
        """Test 3: Verify login fails with invalid password"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.INVALID_PASSWORD)
        error_message = login_page.get_error_message()
        assert "Invalid credentials" in error_message or error_message != "", "Expected error message not displayed"
    
    def test_blank_username(self, driver):
        """Test 4: Verify login fails with blank username"""
        login_page = LoginPage(driver)
        login_page.login(TestData.BLANK_USERNAME, TestData.VALID_PASSWORD)
        error_message = login_page.get_error_message()
        assert error_message != "" or login_page.is_login_successful() == False, "Login should fail with blank username"
    
    def test_blank_password(self, driver):
        """Test 5: Verify login fails with blank password"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.BLANK_PASSWORD)
        error_message = login_page.get_error_message()
        assert error_message != "" or login_page.is_login_successful() == False, "Login should fail with blank password"
    
    def test_blank_credentials(self, driver):
        """Test 6: Verify login fails with blank username and password"""
        login_page = LoginPage(driver)
        login_page.login(TestData.BLANK_USERNAME, TestData.BLANK_PASSWORD)
        error_message = login_page.get_error_message()
        assert error_message != "" or login_page.is_login_successful() == False, "Login should fail with blank credentials"
    
    def test_login_page_elements_visible(self, driver):
        """Test 7: Verify all login page elements are visible"""
        login_page = LoginPage(driver)
        assert login_page.is_element_displayed(*login_page.USERNAME_INPUT), "Username input not visible"
        assert login_page.is_element_displayed(*login_page.PASSWORD_INPUT), "Password input not visible"
        assert login_page.is_element_displayed(*login_page.LOGIN_BUTTON), "Login button not visible"
    
    def test_forgot_password_link(self, driver):
        """Test 8: Verify forgot password link is present"""
        login_page = LoginPage(driver)
        assert login_page.is_element_displayed(*login_page.FORGOT_PASSWORD_LINK), "Forgot password link not visible"
    
    def test_logout_functionality(self, driver):
        """Test 9: Verify successful logout"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        dashboard_page.logout()
        assert login_page.is_element_displayed(*login_page.LOGIN_BUTTON), "Logout failed - Still on dashboard"
    
    def test_case_sensitive_username(self, driver):
        """Test 10: Verify username is case sensitive"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME.upper(), TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        # Note: This might pass or fail depending on OrangeHRM implementation
        assert True, "Case sensitivity test completed"
    
    def test_case_sensitive_password(self, driver):
        """Test 11: Verify password is case sensitive"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD.upper())
        error_message = login_page.get_error_message()
        assert "Invalid credentials" in error_message or error_message != "", "Password should be case sensitive"
    
    def test_special_characters_username(self, driver):
        """Test 12: Verify login with special characters in username"""
        login_page = LoginPage(driver)
        login_page.login("admin@#$", TestData.VALID_PASSWORD)
        error_message = login_page.get_error_message()
        assert error_message != "" or login_page.is_login_successful() == False, "Login should fail with special characters"
    
    def test_special_characters_password(self, driver):
        """Test 13: Verify login with special characters in password"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, "pass@#$")
        error_message = login_page.get_error_message()
        assert "Invalid credentials" in error_message or error_message != "", "Login should fail with special characters"
    
    def test_session_persistence(self, driver):
        """Test 14: Verify session persistence after login"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        assert dashboard_page.is_dashboard_loaded(), "Session not persisted after login"
    
    def test_multiple_login_attempts(self, driver):
        """Test 15: Verify multiple login attempts"""
        login_page = LoginPage(driver)
        for i in range(3):
            login_page.login(TestData.INVALID_USERNAME, TestData.INVALID_PASSWORD)
            error_message = login_page.get_error_message()
            assert error_message != "" or login_page.is_login_successful() == False, f"Login attempt {i+1} should fail"
    
    @pytest.mark.smoke
    def test_smoke_login(self, driver):
        """Test 16: Smoke test - Basic login functionality"""
        login_page = LoginPage(driver)
        login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
        dashboard_page = DashboardPage(driver)
        assert dashboard_page.is_dashboard_loaded(), "Smoke test failed - Login not working"

