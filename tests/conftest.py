"""
Pytest configuration and fixtures
"""
import pytest
from utils.driver_manager import DriverManager
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.test_data import TestData


@pytest.fixture(scope="function")
def driver():
    """Create and return WebDriver instance"""
    driver = DriverManager.get_driver()
    yield driver
    DriverManager.quit_driver(driver)


@pytest.fixture(scope="function")
def login_page(driver):
    """Create and return LoginPage instance"""
    return LoginPage(driver)


@pytest.fixture(scope="function")
def dashboard_page(driver):
    """Create and return DashboardPage instance"""
    return DashboardPage(driver)


@pytest.fixture(scope="function")
def logged_in_session(driver):
    """Login and return driver instance"""
    login_page = LoginPage(driver)
    login_page.login(TestData.VALID_USERNAME, TestData.VALID_PASSWORD)
    yield driver

