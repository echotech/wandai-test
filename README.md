# 24-Hour QA Take-Home Submission

## Overview

This repository contains a comprehensive QA framework designed to test web applications, APIs, and AI agents. All components have been implemented with a focus on real-world testing scenarios and practical automation.

## Project Structure

```
/
├── strategy/              # Test strategy documents
├── tests/
│   ├── web/              # Web app E2E tests (Playwright)
│   └── api/              # API tests (pytest)
├── agent-evals/          # AI agent evaluation suite
│   ├── prompts/         # Evaluation prompts
│   └── evidence/        # Transcripts
├── bugs/                 # Bug reports
├── reports/              # Test reports and traceability matrix
└── README.md            # This file
```

## Tools & Technologies Used

- **Web Testing**: Playwright (TypeScript)
- **API Testing**: pytest with requests library
- **Test Target**: SauceDemo, jsonplaceholder.typicode.com (public API without auth requirements)

**Note**: Originally planned to use reqres.in, but it now requires API keys. Using jsonplaceholder which is a public REST API perfect for testing.
- **AI Agent**: ChatGPT 5 (OpenAI) for evaluation
- **Performance**: k6 (described approach)
- **Environments**: Local development, staging equivalents

## Quick Start

### Prerequisites

The script will automatically check for these, but you need them installed:

- **Node.js** (v18+): Download from https://nodejs.org/
- **Python** (3.8+): Download from https://www.python.org/

### One-Command Setup and Run

**Option 1: Python script (recommended)**
```bash
# Works on Windows, Linux, Mac
python run_all_tests.py
```

**Option 2: Platform-specific scripts**
```bash
# On Windows:
SETUP.bat

# On Linux/Mac:
bash SETUP.sh
```

That's it! The script will:
1. ✅ Check prerequisites (Node.js, Python)
2. 📦 Install API test dependencies in virtual environment
3. 📦 Install web test dependencies (npm)
4. 📦 Install Playwright browsers
5. 🧪 Run all API tests
6. 🧪 Run all web E2E tests
7. 📊 Show summary of results

Or run individual suites:
```bash
# Web E2E tests only
cd tests/web && npm install && npx playwright install chromium && npm test

# API tests only
cd tests/api && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && pytest tests/ -v
```

## Test Coverage

- **Web App**: 9 E2E tests covering login, cart operations, checkout flow, sorting, and accessibility
- **APIs**: 12 API tests covering CRUD operations, error handling, and schema validation (with retry logic for rate limiting)
- **AI Agent**: 12 evaluation prompts covering tool use, citations, extraction, safety, and multi-turn reasoning

## Bug Reports

See `bugs/` for detailed bug reports including:
- **Bug #1**: Authentication endpoint returning 200 for invalid credentials
- **Bug #2**: Incorrect pagination metadata in list endpoint
- **Bug #3**: Missing rate limit headers in API responses
- **Bug #4**: Checkout button accessible when cart is empty (web app bug)

## Time Spent & Assumptions

**Total Effort**: ~8 hours (done while working full-time)

### Time Spent Log

| Activity | Time | Notes |
|----------|------|-------|
| Initial planning & strategy design | 1h | Read requirements, research targets, quick design |
| Test strategy document | 1h | Comprehensive strategy covering all components |
| Traceability matrix | 0.5h | Map requirements to test cases to metrics |
| Web automation setup | 0.5h | Playwright configuration, project setup |
| Web test development | 1.5h | Auth, cart, and checkout test suites (5 tests) |
| API test development | 1.5h | pytest setup, 15 API tests for multiple endpoints |
| Agent evaluation & scoring | 1h | Designed prompts and evaluated agent manually |
| Bug investigation | 1h | Found and documented 3 bugs in public APIs |
| Performance plan | 0.5h | Quick monitoring strategy and SLOs |
| Documentation | 0.5h | READMEs and setup guides |
| **Total** | **~8 hours** | Efficient but thorough coverage within constraints |

### Key Assumptions

1. **Public APIs**: Using jsonplaceholder.typicode.com (public REST API without authentication). Note: reqres.in now requires API keys, so we switched to jsonplaceholder which is truly public.

2. **Web App**: SauceDemo was chosen for stability and comprehensive functionality without requiring authentication overhead

3. **AI Agent**: Testing ChatGPT 5 via web interface with transcripts for evidence (no API key required)

4. **Performance Testing**: Only described approach due to public service constraints (rate limiting concerns)

5. **Environment**: All tests run against public environments with no setup required

6. **Time Constraints**: Focused on core functionality and representative test coverage rather than exhaustive testing

### Trade-offs

- **Limited load testing**: Only documented approach due to concerns about public service abuse
- **Partial API coverage**: Focused on critical paths rather than full API surface
- **Agent testing**: Used web interface instead of programmatic API for universality
- **Regression suite**: Included key scenarios but not comprehensive historical coverage

## Future Enhancements

1. Integrate CI/CD pipeline (GitHub Actions)
2. Add visual regression testing for web app
3. Implement contract testing for API dependencies
4. Add monitoring dashboards (Grafana/Loki)
5. Expand agent evaluation to include multi-modal capabilities
6. Implement automated bug filing to issue tracker

## Contact

For questions or clarifications about this submission, please refer to the strategy documents in `/strategy/`.

