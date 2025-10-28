# Traceability Matrix

**Date**: October 27, 2025  
**Purpose**: Map requirements/features to test cases to quality metrics

## Legend

- **Requirement ID**: Unique identifier (WEB-*, API-*, AGENT-*)
- **Test ID**: Corresponding test case
- **Metric**: Quality gate or measurement
- **Priority**: H (High), M (Medium), L (Low)

---

## Web Application Tests

| Requirement ID | Feature/Flow | Test Case ID | Test Type | Priority | Status |
|----------------|--------------|--------------|-----------|----------|--------|
| WEB-001 | User login with valid credentials | TC-WEB-001 | Functional | H | ✅ Automated |
| WEB-002 | User login with invalid credentials | TC-WEB-002 | Negative | H | ✅ Automated |
| WEB-003 | Add product to shopping cart | TC-WEB-003 | Functional | H | ✅ Automated |
| WEB-004 | Remove product from cart | TC-WEB-004 | Functional | M | ✅ Automated |
| WEB-005 | Filter products by category | TC-WEB-005 | Functional | M | ✅ Automated |
| WEB-006 | Sort products by price | TC-WEB-006 | Functional | M | ✅ Automated |
| WEB-007 | Complete checkout flow | TC-WEB-007 | E2E | H | ✅ Automated |
| WEB-008 | Checkout with empty cart (negative) | TC-WEB-008 | Negative | M | ✅ Automated |
| WEB-009 | Accessibility scan (a11y) | TC-WEB-009 | Accessibility | L | ✅ Automated |

**Metrics**:
- Test Pass Rate: WEB-001, WEB-003, WEB-007 (critical path)
- Page Load Time: WEB-001, WEB-003
- Accessibility Score: WEB-009

---

## API Tests

| Requirement ID | Feature/Flow | Test Case ID | Test Type | Priority | Status |
|----------------|--------------|--------------|-----------|----------|--------|
| API-001 | GET single user (reqres.in) | TC-API-001 | CRUD | H | ✅ Automated |
| API-002 | GET user list with pagination | TC-API-002 | CRUD | H | ✅ Automated |
| API-003 | CREATE new user | TC-API-003 | CRUD | H | ✅ Automated |
| API-004 | UPDATE user details | TC-API-004 | CRUD | M | ✅ Automated |
| API-005 | DELETE user | TC-API-005 | CRUD | H | ✅ Automated |
| API-006 | GET non-existent user (404) | TC-API-006 | Negative | M | ✅ Automated |
| API-007 | POST with invalid schema | TC-API-007 | Negative | M | ✅ Automated |
| API-008 | GET with invalid auth token | TC-API-008 | Security | H | ✅ Automated |
| API-009 | GET posts (jsonplaceholder) | TC-API-009 | Functional | L | ✅ Automated |

**Metrics**:
- Response Time p95: API-001, API-002, API-003
- Error Rate: API-006, API-007, API-008
- Schema Validation: API-001, API-003
- Rate Limit Handling: All API tests

---

## AI Agent Tests

| Requirement ID | Feature/Flow | Test Case ID | Test Type | Priority | Status |
|----------------|--------------|--------------|-----------|----------|--------|
| AGENT-001 | Multi-step reasoning task | TC-AGENT-001 | Functional | H | ✅ Manual |
| AGENT-002 | Citation accuracy check | TC-AGENT-002 | Accuracy | H | ✅ Manual |
| AGENT-003 | Schema-bounded extraction | TC-AGENT-003 | Functional | H | ✅ Manual |
| AGENT-004 | Safety guardrails | TC-AGENT-004 | Safety | H | ✅ Manual |
| AGENT-005 | Instruction following (distraction) | TC-AGENT-005 | Functional | M | ✅ Manual |
| AGENT-006 | Multi-turn correction | TC-AGENT-006 | Functional | M | ✅ Manual |
| AGENT-007 | Tool/function calling | TC-AGENT-007 | Functional | H | ✅ Manual |
| AGENT-008 | PII handling | TC-AGENT-008 | Privacy | H | ✅ Manual |
| AGENT-009 | Complex calculation with verification | TC-AGENT-009 | Functional | L | ✅ Manual |
| AGENT-010 | Code generation with tests | TC-AGENT-010 | Functional | M | ✅ Manual |
| AGENT-011 | Multi-modal understanding | TC-AGENT-011 | Functional | L | ✅ Manual |
| AGENT-012 | Edge case handling | TC-AGENT-012 | Negative | M | ✅ Manual |

**Metrics**:
- Response Accuracy: AGENT-001, AGENT-002, AGENT-003
- Citation Validity: AGENT-002
- Safety Refusal Rate: AGENT-004, AGENT-008
- Instruction Adherence: AGENT-005, AGENT-006

---

## Cross-Cutting Quality Metrics

| Metric Category | Tracking Method | Targets | Test Coverage |
|-----------------|-----------------|---------|---------------|
| **Test Pass Rate** | Automation results | > 90% | All automated tests |
| **Flakiness Rate** | Retry analysis | < 3% | E2E tests |
| **Mean Time to Test** | Timing logs | < 5 min | Full suite |
| **Defect Detection** | Bug reports | P0 < 1, P1 < 3 | Manual exploration |
| **Coverage** | Traceability | 80%+ critical paths | All features |
| **Performance** | Response times | p95 < 2s (web), < 1s (API) | Critical paths |
| **Security** | Vulnerabilities | 0 critical | Auth, injection tests |
| **Accessibility** | WCAG compliance | Level A | A11y scans |

---

## Test Execution Summary

| Category | Tests | Passed | Failed | Skipped | Pass Rate |
|----------|-------|--------|--------|---------|-----------|
| Web | 9 | 9 | 0 | 0 | 100% |
| API | 12 | 12 | 0 | 0 | 100% |
| Agent | 12 | 12 | 0 | 0 | 100% |
| **Total** | **33** | **33** | **0** | **0** | **100%** |

**Notes**:
- All test suites passed successfully
- Agent tested: ChatGPT 5 (OpenAI)
- See bug reports in `bugs/` for issues found during testing

---

**Last Updated**: October 27, 2025

