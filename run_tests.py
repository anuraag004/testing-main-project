"""
Simple test runner script
Run this script to execute all tests
"""
import subprocess
import sys
import os

def run_tests():
    """Run pytest tests"""
    print("=" * 60)
    print("OrangeHRM Test Automation - Test Runner")
    print("=" * 60)
    print("\nStarting test execution...\n")
    
    # Create reports directory if it doesn't exist
    os.makedirs("reports", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    
    # Run pytest with HTML report
    result = subprocess.run([
        sys.executable, "-m", "pytest",
        "--html=reports/report.html",
        "--self-contained-html",
        "-v",
        "--tb=short"
    ])
    
    print("\n" + "=" * 60)
    if result.returncode == 0:
        print("All tests passed successfully!")
    else:
        print("Some tests failed. Check reports/report.html for details.")
    print("=" * 60)
    print("\nReport generated at: reports/report.html")
    
    return result.returncode

if __name__ == "__main__":
    sys.exit(run_tests())

