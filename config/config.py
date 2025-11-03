"""
Configuration file for OrangeHRM Test Automation
"""
import os

class Config:
    # Base URL
    BASE_URL = "https://opensource-demo.orangehrmlive.com"
    
    # Test credentials
    ADMIN_USERNAME = "Admin"
    ADMIN_PASSWORD = "admin123"
    
    # Browser configuration
    BROWSER = os.getenv("BROWSER", "chrome")  # chrome, firefox, edge
    HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    
    # Screenshot and report paths
    SCREENSHOT_DIR = "screenshots"
    REPORT_DIR = "reports"
    
    # Test data
    TEST_DATA_DIR = "test_data"
    
    # Wait timeouts
    SHORT_WAIT = 5
    MEDIUM_WAIT = 10
    LONG_WAIT = 20

