@echo off
REM Alternative batch script for Windows
REM Usage: SETUP.bat

echo ==================================
echo   QA Test Suite Runner (Windows)
echo ==================================
echo.

REM Check Node.js
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Node.js not found. Install from https://nodejs.org/
    exit /b 1
)
echo ✅ Node.js: 
node --version

REM Check Python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python not found. Install from https://www.python.org/
    exit /b 1
)
echo ✅ Python: 
python --version
echo.

REM Run the Python script
python run_all_tests.py

