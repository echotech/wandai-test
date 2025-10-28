# Web E2E Test Suite

SauceDemo end-to-end tests using Playwright.

## Setup

```bash
# Install dependencies
npm install

# Install Playwright browsers
npm run install:browsers
# OR
npx playwright install chromium
```

## Running Tests

```bash
# Run all tests
npm test

# Run in headed mode (see browser)
npm run test:headed

# Run in debug mode
npm run test:debug

# Generate and view HTML report
npm run test:report
```

## Test Files

- `auth.spec.ts` - Authentication tests (login, error handling, accessibility)
- `cart.spec.ts` - Shopping cart operations (add, remove, empty cart)
- `checkout.spec.ts` - Complete checkout flow and product sorting

## Test Coverage

Total: 5 tests covering:
- User authentication (valid/invalid credentials)
- Product cart management
- Complete checkout flow
- Product filtering and sorting
- Accessibility checks

## Configuration

Playwright configuration is in `playwright.config.ts`:
- Base URL: https://www.saucedemo.com
- Browser: Chromium
- Timeout: 30 seconds
- Retries: 2
- Screenshots on failure
- Video on failure

## Test Results

Expected results: 5/5 passing

See `test-results.json` for detailed execution results.

