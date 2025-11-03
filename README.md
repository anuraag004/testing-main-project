# OrangeHRM QA Automation Project

## Project Overview
This is a comprehensive QA Automation project for OrangeHRM (Open Source HR Management System) with 50+ automated test cases covering authentication, PIM, Leave, and Recruitment modules, plus load testing with JMeter for 500+ concurrent users.

## Technology Stack
- **Language**: Python 3.8+
- **Test Framework**: pytest
- **Web Automation**: Selenium WebDriver
- **Load Testing**: Apache JMeter
- **Reporting**: pytest-html, Allure
- **Architecture**: Page Object Model (POM)

## Project Structure
```
.
├── config/                 # Configuration files
│   └── config.py          # Test configuration
├── pages/                  # Page Object Model classes
│   ├── base_page.py       # Base page class
│   ├── login_page.py      # Login page
│   ├── dashboard_page.py  # Dashboard page
│   ├── pim_page.py        # PIM module page
│   ├── leave_page.py      # Leave module page
│   └── recruitment_page.py # Recruitment module page
├── tests/                  # Test cases
│   ├── conftest.py        # Pytest fixtures
│   ├── test_authentication.py  # 16 authentication tests
│   ├── test_pim.py        # 16 PIM tests
│   ├── test_leave.py      # 17 leave tests
│   └── test_recruitment.py # 13 recruitment tests
├── utils/                  # Utility functions
│   ├── driver_manager.py  # WebDriver management
│   └── test_data.py       # Test data generators
├── jmeter/                 # JMeter load testing
│   ├── orangehrm_load_test.jmx  # Load test plan
│   └── README.md          # JMeter documentation
├── reports/                # Test reports (generated)
├── screenshots/            # Screenshots (generated)
├── requirements.txt        # Python dependencies
├── pytest.ini             # Pytest configuration
└── README.md              # This file
```

## Test Coverage

### Authentication Module (16 tests)
- Valid login scenarios
- Invalid credentials handling
- Blank field validations
- Case sensitivity tests
- Special character handling
- Session management
- Logout functionality

### PIM Module (16 tests)
- Add employee with all fields
- Add employee without middle name
- Employee search functionality
- Edit employee details
- Delete employee
- Employee list navigation
- Validation tests
- Special character handling

### Leave Module (17 tests)
- Apply leave with different leave types
- Single day leave application
- Multiple days leave application
- Leave list navigation
- Leave entitlements
- Date validation
- Past/future date handling

### Recruitment Module (13 tests)
- Add candidate with all fields
- Candidate search
- Delete candidate
- Email validation
- Field validations
- Multiple candidates handling

**Total: 62+ Test Cases**

## Prerequisites

### Python Setup
1. Install Python 3.8 or higher
   - Download from: https://www.python.org/downloads/
   - Verify installation: `python --version`

2. Install pip (usually comes with Python)
   - Verify: `pip --version`

### Browser Drivers
- Chrome: Automatically managed by webdriver-manager
- Firefox: Automatically managed by webdriver-manager
- Edge: Automatically managed by webdriver-manager

### JMeter (for Load Testing)
1. Download Apache JMeter 5.6 or higher
   - Download from: https://jmeter.apache.org/download_jmeter.cgi
   - Extract and add to PATH

## Installation

### 1. Clone or Download the Project
```bash
cd "C:\Users\Anurag negi\Teting project"
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Verify Installation
```bash
pytest --version
python -c "import selenium; print(selenium.__version__)"
```

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test Module
```bash
# Authentication tests
pytest tests/test_authentication.py -v

# PIM tests
pytest tests/test_pim.py -v

# Leave tests
pytest tests/test_leave.py -v

# Recruitment tests
pytest tests/test_recruitment.py -v
```

### Run Tests by Marker
```bash
# Smoke tests only
pytest -m smoke -v

# Authentication tests only
pytest -m authentication -v

# PIM tests only
pytest -m pim -v

# Leave tests only
pytest -m leave -v

# Recruitment tests only
pytest -m recruitment -v

# Regression tests
pytest -m regression -v
```

### Run Tests in Parallel
```bash
pytest -n auto
```

### Run with HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run with Allure Report
```bash
# Generate Allure results
pytest --alluredir=allure-results

# Generate Allure report
allure serve allure-results
```

### Run with Specific Browser
```bash
# Set environment variable
set BROWSER=chrome    # Windows
export BROWSER=firefox  # Linux/Mac

pytest
```

### Run in Headless Mode
```bash
# Set environment variable
set HEADLESS=true     # Windows
export HEADLESS=true   # Linux/Mac

pytest
```

## Load Testing with JMeter

### Using JMeter GUI
1. Open JMeter:
   ```bash
   jmeter
   ```

2. Open test plan:
   - File → Open → `jmeter/orangehrm_load_test.jmx`

3. Configure:
   - Threads (Users): 500
   - Ramp-up Time: 60 seconds

4. Run the test

### Using Command Line (Non-GUI)
```bash
cd jmeter
jmeter -n -t orangehrm_load_test.jmx -l results.jtl -e -o reports/
```

### View Results
- Open `jmeter/reports/index.html` in browser
- View performance metrics, charts, and statistics

## Configuration

### Modify Test Configuration
Edit `config/config.py`:
- Base URL
- Credentials
- Browser settings
- Wait timeouts

### Modify Test Data
Edit `utils/test_data.py`:
- Test credentials
- Test data generators
- Leave types
- Vacancy names

## Test Reports

### HTML Reports
- Location: `reports/report.html`
- Generated automatically after test execution
- Contains: Test results, pass/fail statistics, execution time

### Screenshots
- Location: `screenshots/` (if configured)
- Captured on test failures

### Allure Reports
- Location: `allure-results/` and `allure-report/`
- Rich interactive reports with charts and graphs

## Troubleshooting

### Common Issues

1. **WebDriver Issues**
   - Ensure internet connection (for automatic driver download)
   - Check browser version compatibility
   - Try updating Selenium: `pip install --upgrade selenium`

2. **Test Failures**
   - Verify OrangeHRM demo site is accessible
   - Check credentials in `config/config.py`
   - Ensure stable internet connection

3. **Import Errors**
   - Verify all dependencies installed: `pip install -r requirements.txt`
   - Check Python path and virtual environment

4. **JMeter Issues**
   - Verify JMeter installation
   - Check Java version (JMeter requires Java 8+)
   - Increase heap size if out of memory

5. **Slow Test Execution**
   - Reduce wait times in `config/config.py`
   - Run tests in headless mode
   - Use parallel execution: `pytest -n auto`

## Best Practices

1. **Test Data Management**
   - Use random test data to avoid conflicts
   - Clean up test data after execution

2. **Test Organization**
   - Group related tests in same file
   - Use descriptive test names
   - Add appropriate markers

3. **Maintenance**
   - Update locators if UI changes
   - Keep dependencies updated
   - Review and update test cases regularly

4. **Reporting**
   - Generate reports after each test run
   - Archive reports for historical analysis
   - Share reports with stakeholders

## Continuous Integration

### GitHub Actions Example
```yaml
name: Test Automation

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.8'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest --html=reports/report.html
      - name: Upload reports
        uses: actions/upload-artifact@v2
        with:
          name: test-reports
          path: reports/
```

## Future Enhancements

1. API Testing integration
2. Database validation
3. Cross-browser testing matrix
4. Mobile testing
5. Visual regression testing
6. Test data management tools
7. CI/CD pipeline integration

## Support and Documentation

- **OrangeHRM Demo**: https://opensource-demo.orangehrmlive.com
- **Selenium Documentation**: https://www.selenium.dev/documentation/
- **pytest Documentation**: https://docs.pytest.org/
- **JMeter Documentation**: https://jmeter.apache.org/usermanual/

## Author
QA Automation Project for OrangeHRM

## License
This project is for educational and testing purposes.

## Version History
- **v1.0** (2024): Initial release with 50+ test cases and JMeter load testing

