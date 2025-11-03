"""
WebDriver Manager for Selenium
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import Config


class DriverManager:
    """Manages WebDriver instances"""
    
    @staticmethod
    def get_driver():
        """Initialize and return WebDriver based on configuration"""
        browser = Config.BROWSER.lower()
        
        if browser == "chrome":
            options = ChromeOptions()
            if Config.HEADLESS:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")
            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            
        elif browser == "firefox":
            options = FirefoxOptions()
            if Config.HEADLESS:
                options.add_argument("--headless")
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)
            
        elif browser == "edge":
            options = EdgeOptions()
            if Config.HEADLESS:
                options.add_argument("--headless")
            service = EdgeService(EdgeChromiumDriverManager().install())
            driver = webdriver.Edge(service=service, options=options)
            
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.maximize_window()
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """Close and quit WebDriver"""
        if driver:
            driver.quit()

