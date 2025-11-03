# Test Execution Guide

## Quick Start Guide

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run All Tests
```bash
pytest
```

### Step 3: View Reports
Open `reports/report.html` in your browser

## Detailed Test Execution

### Authentication Tests
```bash
# Run all authentication tests
pytest tests/test_authentication.py -v

# Run specific test
pytest tests/test_authentication.py::TestAuthentication::test_valid_login -v
```

### PIM Tests
```bash
# Run all PIM tests
pytest tests/test_pim.py -v

# Run smoke test
pytest tests/test_pim.py -m smoke -v
```

### Leave Tests
```bash
# Run all leave tests
pytest tests/test_leave.py -v
```

### Recruitment Tests
```bash
# Run all recruitment tests
pytest tests/test_recruitment.py -v
```

## Test Execution Modes

### 1. Sequential Execution
```bash
pytest -v
```

### 2. Parallel Execution
```bash
pytest -n auto -v
```

### 3. Stop on First Failure
```bash
pytest -x
```

### 4. Run Failed Tests Only
```bash
pytest --lf
```

### 5. Run Last Failed Tests First
```bash
pytest --ff
```

## Reporting Options

### HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

### JSON Report
```bash
pytest --json-report --json-report-file=reports/report.json
```

### Allure Report
```bash
# Generate results
pytest --alluredir=allure-results

# Generate and open report
allure serve allure-results
```

## Load Testing Execution

### JMeter GUI Mode
1. Open JMeter
2. Load `jmeter/orangehrm_load_test.jmx`
3. Click Run

### JMeter CLI Mode
```bash
cd jmeter
jmeter -n -t orangehrm_load_test.jmx -l results.jtl -e -o reports/
```

## Environment Variables

### Browser Selection
```bash
# Windows
set BROWSER=chrome
set BROWSER=firefox
set BROWSER=edge

# Linux/Mac
export BROWSER=chrome
export BROWSER=firefox
export BROWSER=edge
```

### Headless Mode
```bash
# Windows
set HEADLESS=true

# Linux/Mac
export HEADLESS=true
```

## Test Execution Best Practices

1. **Run Smoke Tests First**
   ```bash
   pytest -m smoke
   ```

2. **Run by Module**
   - Start with authentication
   - Then PIM, Leave, Recruitment

3. **Monitor Test Execution**
   - Watch console output
   - Check for errors early

4. **Review Reports**
   - Check HTML reports after execution
   - Analyze failures
   - Review performance metrics

## Troubleshooting Execution Issues

### Issue: Tests Timeout
**Solution**: Increase wait times in `config/config.py`

### Issue: Element Not Found
**Solution**: 
- Check if OrangeHRM site is accessible
- Verify locators are correct
- Add explicit waits

### Issue: Browser Not Launching
**Solution**:
- Check browser installation
- Verify driver compatibility
- Try different browser

### Issue: Import Errors
**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

## Performance Tips

1. Use headless mode for faster execution
2. Run tests in parallel
3. Use appropriate wait times
4. Close browsers properly after tests

