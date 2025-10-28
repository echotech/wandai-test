#!/bin/bash
# Alternative shell script for Unix-like systems (Linux/Mac)
# Usage: bash SETUP.sh

echo "=================================="
echo "  QA Test Suite Runner (Unix)"
echo "=================================="
echo ""

# Check prerequisites
echo "Checking prerequisites..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Install from https://nodejs.org/"
    exit 1
fi
echo "✅ Node.js: $(node --version)"

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Install from https://www.python.org/"
    exit 1
fi
echo "✅ Python: $(python3 --version)"
echo ""

# Run the Python script
python3 run_all_tests.py

