#!/usr/bin/env python3
"""
One-command test runner for all test suites.
Works on Windows, Linux, and Mac.
Runs web E2E tests, API tests, and provides summary.
"""
import subprocess
import sys
import os
import shutil
from pathlib import Path

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")

def check_prerequisites():
    """Check if Node.js and Python are installed."""
    print_header("Checking Prerequisites")
    
    issues = []
    
    # Check Node.js
    node_ok = False
    npm_ok = False
    
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True, timeout=5)
        if result.returncode == 0 and result.stdout.strip():
            print(f"[OK] Node.js installed: {result.stdout.strip()}")
            node_ok = True
        else:
            print(f"[WARN] Node.js returned non-zero exit code or no output")
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"[WARN] Node.js check failed: {e}")
    
    # Check npm
    try:
        # Try npm directly, or npm.cmd on Windows
        if sys.platform == "win32":
            cmd = ["npm.cmd", "--version"]
        else:
            cmd = ["npm", "--version"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        if result.returncode == 0 and result.stdout.strip():
            print(f"[OK] npm installed: {result.stdout.strip()}")
            npm_ok = True
        else:
            print(f"[WARN] npm returned non-zero exit code or no output")
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"[WARN] npm check failed: {e}")
    
    # If Node.js is found but npm check failed, assume npm is available (npm comes with Node.js)
    if not node_ok:
        issues.append("Node.js")
    elif not npm_ok:
        print("[INFO] npm check inconclusive, assuming npm is available (comes with Node.js)")
        npm_ok = True
    
    if not npm_ok:
        issues.append("npm")
    
    # Check Python
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 8:
        print(f"[OK] Python installed: {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        issues.append("Python 3.8+")
        print(f"[FAIL] Python version too old: {python_version.major}.{python_version.minor}")
    
    if issues:
        print("\n[FAIL] Missing prerequisites:")
        for item in issues:
            print(f"   - {item}")
        print("\nPlease install:")
        print("   - Node.js: https://nodejs.org/")
        print("   - Python 3.8+: https://www.python.org/")
        return False
    
    print("\n[OK] All prerequisites found!")
    return True

def run_command(cmd, cwd=None, capture_output=False, check=False):
    """Run a command and return the result."""
    # On Windows with npm/node, use shell=True to find .cmd files
    use_shell = isinstance(cmd, str) or (sys.platform == "win32" and isinstance(cmd, list) and cmd[0] in ["npm", "node", "npx"])
    
    try:
        result = subprocess.run(
            cmd,
            shell=use_shell,
            cwd=cwd,
            capture_output=capture_output,
            text=True,
            check=check
        )
        return result
    except Exception as e:
        print(f"[FAIL] Error running command: {e}")
        return subprocess.CompletedProcess(args=cmd, returncode=1, stdout="", stderr=str(e))

def setup_api_tests():
    """Setup API test environment."""
    print_header("Setting up API Test Environment")
    
    api_dir = Path("tests/api")
    
    if not api_dir.exists():
        print("[FAIL] tests/api directory not found")
        return False
    
    venv_path = api_dir / "venv"
    
    # Create venv if it doesn't exist
    if not venv_path.exists():
        print("[SETUP] Creating virtual environment...")
        result = run_command([sys.executable, "-m", "venv", "venv"], cwd=api_dir, check=True)
        if result.returncode != 0:
            print("[FAIL] Failed to create virtual environment")
            return False
        print("[OK] Virtual environment created")
    
    # Determine pip path based on OS
    if sys.platform == "win32":
        pip_path = venv_path / "Scripts" / "pip.exe"
    else:
        pip_path = venv_path / "bin" / "pip"
    
    # Install dependencies
    print("[SETUP] Installing Python dependencies...")
    result = run_command([str(pip_path), "install", "-q", "-r", "requirements.txt"], cwd=api_dir)
    if result.returncode != 0:
        print("[FAIL] Failed to install dependencies")
        print(f"   Error: {result.stderr}")
        return False
    
    print("[OK] API test environment ready")
    return True

def setup_web_tests():
    """Setup web test environment."""
    print_header("Setting up Web Test Environment")
    
    web_dir = Path("tests/web")
    
    if not web_dir.exists():
        print("[FAIL] tests/web directory not found")
        return False
    
    # Install npm dependencies
    if not (web_dir / "node_modules").exists():
        print("[SETUP] Installing npm dependencies...")
        result = run_command(["npm", "install", "--silent"], cwd=web_dir)
        if result.returncode != 0:
            print("[FAIL] Failed to install npm dependencies")
            print(f"   Error: {result.stderr}")
            return False
        print("[OK] npm dependencies installed")
    else:
        print("[OK] npm dependencies already installed")
    
    # Install Playwright browsers (always check/install to ensure they're available)
    print("[SETUP] Installing Playwright browsers...")
    result = run_command(["npx", "playwright", "install", "chromium"], cwd=web_dir, capture_output=True)
    if result.returncode != 0:
        print("[WARN] Playwright browser installation failed:")
        print(f"   {result.stderr}")
        print("   Trying to continue anyway...")
    else:
        print("[OK] Playwright browsers ready")
    
    print("[OK] Web test environment ready")
    return True

def run_api_tests():
    """Run API tests."""
    print_header("Running API Tests")
    
    api_dir = Path("tests/api")
    
    # Determine pytest path based on OS
    if sys.platform == "win32":
        pytest_path = api_dir / "venv" / "Scripts" / "pytest.exe"
    else:
        pytest_path = api_dir / "venv" / "bin" / "pytest"
    
    # Run pytest from api_dir so it finds pytest.ini
    result = run_command([str(pytest_path), "-v", "--tb=short"], cwd=api_dir)
    
    if result.returncode == 0:
        print("\n[OK] API tests completed successfully")
    else:
        print("\n[FAIL] API tests failed")
    
    return result.returncode

def run_web_tests():
    """Run web tests."""
    print_header("Running Web E2E Tests")
    
    web_dir = Path("tests/web")
    
    # Run tests in CI mode (headless)
    result = run_command(["npm", "test"], cwd=web_dir)
    
    if result.returncode == 0:
        print("\n[OK] Web tests completed successfully")
    else:
        print("\n[FAIL] Web tests failed")
    
    return result.returncode

def print_summary(api_result, web_result):
    """Print summary of test results."""
    print_header("Test Summary")
    
    api_status = "[OK] PASSED" if api_result == 0 else "[FAIL] FAILED"
    web_status = "[OK] PASSED" if web_result == 0 else "[FAIL] FAILED"
    
    print(f"API Tests:    {api_status}")
    print(f"Web Tests:    {web_status}")
    print("\n" + "=" * 70)
    
    if api_result == 0 and web_result == 0:
        print("\n[SUCCESS] All tests passed!")
        return 0
    else:
        print("\n[WARN]  Some tests failed. See details above.")
        return 1

def main():
    """Main entry point."""
    print("\n" + "=" * 70)
    print("  QA Test Suite Runner")
    print("=" * 70)
    
    # Check we're in the right directory
    if not Path("tests").exists():
        print("\n[FAIL] Error: tests directory not found")
        print("   Please run this script from the project root:")
        print("   python run_all_tests.py")
        sys.exit(1)
    
    if not Path("run_all_tests.py").exists():
        print("\n[FAIL] Error: run_all_tests.py not found")
        print("   Please run from the project root directory")
        sys.exit(1)
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n[FAIL] Prerequisites check failed. Please install missing requirements.")
        sys.exit(1)
    
    # Setup environments
    if not setup_api_tests():
        print("\n[FAIL] Failed to setup API test environment")
        sys.exit(1)
    
    if not setup_web_tests():
        print("\n[FAIL] Failed to setup web test environment")
        sys.exit(1)
    
    # Run tests
    api_result = run_api_tests()
    web_result = run_web_tests()
    
    # Print summary
    exit_code = print_summary(api_result, web_result)
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
