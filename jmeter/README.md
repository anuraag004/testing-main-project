# JMeter Load Testing for OrangeHRM

## Overview
This JMeter test plan is configured to perform load testing on OrangeHRM with 500+ concurrent users.

## Test Configuration
- **Concurrent Users**: 500
- **Ramp-up Time**: 60 seconds
- **Test Scenarios**: 
  1. Login
  2. Navigate to Dashboard
  3. Navigate to PIM
  4. Navigate to Leave
  5. Navigate to Recruitment

## Prerequisites
1. Install Apache JMeter (version 5.6 or higher)
   - Download from: https://jmeter.apache.org/download_jmeter.cgi
   - Extract and add JMeter bin directory to PATH

## Running the Load Test

### Using JMeter GUI
1. Open JMeter GUI:
   ```bash
   jmeter
   ```

2. Open the test plan:
   - File → Open → Select `orangehrm_load_test.jmx`

3. Configure test parameters:
   - Update number of threads (users) if needed
   - Update ramp-up time
   - Update base URL if testing different environment

4. Run the test:
   - Click the green "Run" button or press Ctrl+R

### Using Command Line (Non-GUI Mode)
```bash
jmeter -n -t orangehrm_load_test.jmx -l results.jtl -e -o reports/
```

**Parameters:**
- `-n`: Non-GUI mode
- `-t`: Test plan file
- `-l`: Results file (JTL format)
- `-e`: Generate HTML report
- `-o`: Output directory for HTML report

## Test Results

### Viewing Results in GUI
- **View Results Tree**: Detailed view of each request
- **Summary Report**: Summary statistics
- **Aggregate Report**: Aggregate statistics

### HTML Report
After running in non-GUI mode, open `reports/index.html` in a browser to view:
- Dashboard with key metrics
- Statistics table
- Charts and graphs
- Error analysis

## Key Metrics to Monitor
1. **Response Time**: Average, Min, Max, 90th percentile
2. **Throughput**: Requests per second
3. **Error Rate**: Percentage of failed requests
4. **Active Threads**: Number of concurrent users
5. **Latency**: Time from request to first response

## Performance Benchmarks
- **Target Response Time**: < 2 seconds for 90% of requests
- **Target Error Rate**: < 1%
- **Target Throughput**: > 100 requests/second

## Troubleshooting
1. **Out of Memory**: Increase JMeter heap size:
   ```bash
   set HEAP=-Xms1g -Xmx4g -XX:MaxMetaspaceSize=512m
   ```

2. **Connection Errors**: Check network connectivity and server availability

3. **High Response Times**: Consider reducing concurrent users or increasing ramp-up time

## Customization
To modify the load test:
1. Adjust thread count in ThreadGroup
2. Modify ramp-up time
3. Add/remove test scenarios
4. Update test data (username, password, URLs)

