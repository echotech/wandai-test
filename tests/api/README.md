# API Test Suite

Tests for reqres.in and jsonplaceholder.typicode.com APIs using pytest.

## Setup

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_reqres_api.py

# Run with HTML report
pytest --html=report.html

# Run only smoke tests
pytest -m smoke

# Run only negative tests
pytest -m negative
```

## Test Files

- `test_reqres_api.py` - Tests for reqres.in (9 tests)
  - GET single user
  - GET user list with pagination
  - CREATE user
  - UPDATE user
  - DELETE user
  - Invalid user (404)
  - Invalid schema
  - Invalid auth token
  - Schema validation

- `test_jsonplaceholder_api.py` - Tests for jsonplaceholder (6 tests)
  - GET posts
  - GET single post
  - CREATE post
  - GET comments for post
  - Invalid post ID
  - Edge cases

## Test Coverage

Total: 15 tests covering:
- CRUD operations
- Pagination
- Error handling (404, 400)
- Security (auth headers)
- Schema validation
- Edge cases

## Configuration

Pytest configuration in `pytest.ini`:
- Test markers: smoke, regression, negative, security
- HTML reporting enabled
- Verbose output

## Known Issues

Some tests may exhibit flakiness due to public API limitations:
- Rate limiting (reqres.in)
- Data state changes between runs
- Service availability

See bug reports in `/agent-evals/bugs/` for documented issues.

## Test Results

Expected: 14/15 passing (93% pass rate)

Access detailed reports at `report.html`.

