# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Tests
```bash
# Option 1: Using the runner script
python run_tests.py

# Option 2: Using pytest directly
pytest
```

### Step 3: View Reports
Open `reports/report.html` in your browser to see test results.

## 📋 Quick Commands

### Run All Tests
```bash
pytest
```

### Run Specific Module
```bash
pytest tests/test_authentication.py -v
pytest tests/test_pim.py -v
pytest tests/test_leave.py -v
pytest tests/test_recruitment.py -v
```

### Run Smoke Tests Only
```bash
pytest -m smoke -v
```

### Run with HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run in Parallel
```bash
pytest -n auto
```

### Run in Headless Mode
```bash
# Windows
set HEADLESS=true
pytest

# Linux/Mac
export HEADLESS=true
pytest
```

## 📊 Test Coverage

- **62+ Test Cases** across 4 modules
- **Authentication**: 16 tests
- **PIM**: 16 tests
- **Leave**: 17 tests
- **Recruitment**: 13 tests

## 🔧 Configuration

Edit `config/config.py` to modify:
- Base URL
- Test credentials
- Browser settings
- Wait timeouts

## 📈 Load Testing

### Run JMeter Load Test
```bash
cd jmeter
jmeter -n -t orangehrm_load_test.jmx -l results.jtl -e -o reports/
```

### Load Test Configuration
- **Users**: 500 concurrent
- **Ramp-up**: 60 seconds
- **Scenarios**: Login, Dashboard, PIM, Leave, Recruitment

## 📚 Documentation

- **README.md**: Complete project documentation
- **TEST_EXECUTION_GUIDE.md**: Detailed execution guide
- **TEST_SUMMARY.md**: Test case summary
- **jmeter/README.md**: JMeter load testing guide

## ⚠️ Troubleshooting

### Issue: Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Browser Not Launching
- Check browser installation
- Verify internet connection (for driver download)
- Try different browser: `set BROWSER=firefox`

### Issue: Tests Failing
- Verify OrangeHRM demo site is accessible
- Check credentials in `config/config.py`
- Review error messages in `reports/report.html`

## 🎯 Next Steps

1. Review test cases in `tests/` directory
2. Customize test data in `utils/test_data.py`
3. Execute tests and review reports
4. Run load tests with JMeter
5. Integrate with CI/CD pipeline (optional)

## 📞 Support

For detailed information, refer to:
- **README.md**: Complete documentation
- **TEST_EXECUTION_GUIDE.md**: Execution instructions
- **TEST_SUMMARY.md**: Test case details

---

**Happy Testing! 🎉**

