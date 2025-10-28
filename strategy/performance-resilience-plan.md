# Performance & Resilience Testing Plan

**Date**: October 27, 2025  
**Author**: QA Engineering Team  
**Purpose**: Define lightweight performance benchmarks and monitoring strategy

---

## Executive Summary

Due to testing against public services, we've designed a non-intrusive performance testing approach that documents metrics, monitoring strategy, and resilience patterns without causing disruption to free resources.

## 1. Performance Testing Approach

### 1.1 Web Application (SauceDemo)

**Target Metrics**:
- Page load time: < 3 seconds
- Time to Interactive (TTI): < 5 seconds
- Cart manipulation latency: < 500ms
- Form submission: < 1 second

**Measurement Method**: Playwright built-in timing
```typescript
// Example measurement in test
const startTime = Date.now();
await page.goto('/inventory.html');
const loadTime = Date.now() - startTime;
expect(loadTime).toBeLessThan(3000);
```

**Benchmark Approach**:
- Measure critical paths (login → inventory, add to cart → checkout)
- Track response times for 10 iterations
- Calculate p50, p95, p99 percentiles
- Alert if p95 exceeds threshold

### 1.2 API Performance

**Target Metrics**:
- Single GET request: < 500ms (p95)
- Single POST request: < 1s (p95)
- Sequential CRUD operations: < 3s total
- Batch requests (10): < 2s

**Measurement Method**: pytest-timing + custom logging
```python
import time
import statistics

def test_api_performance():
    latencies = []
    for _ in range(20):
        start = time.time()
        response = requests.get(f"{BASE_URL}/users/1")
        latencies.append((time.time() - start) * 1000)
    
    p95 = statistics.quantiles(latencies, n=20)[18]
    assert p95 < 500, f"p95 latency {p95}ms exceeds 500ms threshold"
```

**Constraints**:
- Limit to 1 request per second (RPS) to avoid overwhelming public APIs
- No concurrent load testing
- Sequential requests only

### 1.3 AI Agent Performance

**Metrics Tracked**:
- Response generation time
- Token usage per request
- Context processing efficiency

**Approach**: Manual measurement during evaluation
- Document average response time per prompt type
- Track token usage via API (if available) or estimate
- Note any performance degradation patterns

---

## 2. Load Testing Strategy

### 2.1 Constraints

⚠️ **Important**: Cannot perform aggressive load testing on public services

**Rationale**:
1. Respectful use of free public APIs
2. Risk of getting rate-limited or blocked
3. Shared infrastructure with other users
4. Ethical testing practices

### 2.2 Safe Micro-Benchmarks

**For Web App**:
- Run E2E suite 5 times in sequence
- Measure average execution time
- Track flakiness (retry rate)
- Document browser resource usage

**For APIs**:
- Single-threaded sequential requests
- 1 RPS maximum
- Total duration: 60 seconds (60 requests max)
- Monitor for any degradation

**Hypothetical Load Test Script** (k6 - not executed):
```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 1 },  // Ramp up to 1 RPS
    { duration: '30s', target: 1 },  // Maintain 1 RPS
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% of requests under 500ms
  },
};

export default function () {
  const response = http.get('https://reqres.in/api/users/1');
  check(response, {
    'status is 200': (r) => r.status === 200,
    'response time < 500ms': (r) => r.timings.duration < 500,
  });
  sleep(1);
}
```

**Note**: This script is documented but not run to avoid impacting public services.

### 2.3 Hypothetical Production Load Testing

If testing against our own infrastructure, we would:

1. **Ramp-up Strategy**:
   - Start: 0 RPS
   - Ramp to 10 RPS over 2 minutes
   - Maintain 10 RPS for 5 minutes
   - Ramp down to 0 over 1 minute

2. **Load Test Scenarios**:
   ```
   - Normal load: 5 RPS sustained
   - Peak load: 25 RPS burst
   - Stress test: 50 RPS until failure
   - Spike test: 0 to 100 RPS instantly
   ```

3. **Key Metrics**:
   - Response time distribution (p50, p95, p99)
   - Error rate (target: < 0.1%)
   - Throughput (requests/second)
   - Resource utilization (CPU, memory, network)

---

## 3. Resilience & Fault Tolerance

### 3.1 Failure Scenarios Tested

| Scenario | Test Method | Expected Behavior |
|----------|-------------|-------------------|
| Network timeout | Simulate via timeout config | Graceful error message, retry option |
| Invalid response format | Mock malformed JSON | Log error, don't crash |
| Service unavailable (503) | Hit during maintenance | Exponential backoff, user notification |
| Partial data | Simulate truncated response | Validate completeness, retry if needed |

### 3.2 Retry Strategies

**Web App**: 
- Playwright automatic retries (2x on failure)
- Explicit waits to handle flakiness
- Network idle detection

**API**: 
```python
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
)
adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("http://", adapter)
session.mount("https://", adapter)
```

**Backoff Pattern**:
1. First retry: immediate
2. Second retry: 2 seconds delay
3. Third retry: 4 seconds delay
4. Give up and report error

### 3.3 Circuit Breaker Pattern

For production services, implement circuit breaker:
- Open after 5 consecutive failures
- Half-open after 30 seconds
- Close on successful response

---

## 4. Monitoring & Observability

### 4.1 Key Metrics (SLOs)

**Web App**:
- Availability: 99.9% uptime
- Response time p95: < 3s
- Error rate: < 1% of requests

**APIs**:
- Availability: 99.95% uptime
- Response time p95: < 1s
- Error rate: < 0.5%

**Agent**:
- Response accuracy: > 90%
- Response time p95: < 10s
- Safety pass rate: 100%

### 4.2 Monitoring Stack (Hypothetical)

**Tools**:
- Prometheus: Metrics collection
- Grafana: Visualization dashboards
- Loki: Log aggregation
- Alertmanager: Alerting

**Key Dashboards**:
1. **System Health**: Uptime, response times, error rates
2. **Performance Trends**: Latency trends, throughput
3. **Error Analysis**: Error types, frequency, root causes
4. **User Impact**: Failed transactions, user-reported issues

### 4.3 Alerting Rules

**Critical Alerts** (PagerDuty):
- Service down (5xx errors > 5% for 5 minutes)
- Response time p95 > 5s for 10 minutes
- Database connection failures

**Warning Alerts** (Slack):
- Response time p95 > 2s for 15 minutes
- Error rate > 1% for 15 minutes
- High memory usage (> 80%)

### 4.4 What We'd Monitor in Production

```yaml
# Example Prometheus metrics
http_request_duration_seconds:
  - histogram (p50, p95, p99)
  - Labels: endpoint, method, status

http_request_total:
  - counter
  - Labels: endpoint, method, status

database_connection_pool:
  - gauge (active, idle connections)

api_errors_total:
  - counter
  - Labels: error_type, severity
```

---

## 5. Observability Implementation

### 5.1 Structured Logging

**Web Tests**:
```typescript
// Playwright test with logging
test('checkout flow', async ({ page }) => {
  console.log('[TEST] Starting checkout flow');
  await page.goto('/');
  console.log('[TEST] Navigated to homepage');
  
  // ... test steps with logging ...
  
  console.log('[TEST] Checkout flow completed successfully');
});
```

**API Tests**:
```python
import logging

logger = logging.getLogger('api_tests')

def test_create_user():
    logger.info(f"Creating user with name: {name}")
    response = requests.post(...)
    logger.info(f"Response status: {response.status_code}")
    
    if response.status_code != 201:
        logger.error(f"Failed to create user: {response.text}")
```

### 5.2 Distributed Tracing

**Concept**: Track request flow across services
- Web → API → Database
- Capture timing, errors, context
- Tools: Jaeger, Zipkin

### 5.3 Performance Profiling

**Web**:
- Lighthouse CI for Web Vitals
- Chrome DevTools Performance tab
- WebPageTest integration

**API**:
- pytest-profiling for slow tests
- APM tools (New Relic, Datadog)
- Custom timing decorators

---

## 6. Error Budget & SLA

### 6.1 Error Budget Framework

**Quarterly Budget**: 99.9% uptime = 43 minutes downtime allowed

**Spend Tracking**:
- Track downtime minutes per month
- Alert when 50% of budget consumed
- Block releases if budget exhausted

### 6.2 Response to Budget Breach

1. **50% Budget Used**: Review recent deployments, investigate
2. **75% Budget Used**: Halt non-critical releases, emergency response team
3. **100% Budget Used**: Freeze all releases until stability restored

---

## 7. Recommendations

### Short-term (Immediate)
- ✅ Document current performance baselines
- ✅ Implement retry mechanisms with exponential backoff
- ✅ Add structured logging to all tests
- ✅ Set up basic monitoring dashboards

### Medium-term (Next Quarter)
- Implement distributed tracing
- Add synthetic monitoring (uptime checks every 5 min)
- Expand performance test coverage
- Build custom load testing framework

### Long-term (Next 6 Months)
- Migrate to observability-driven testing
- Implement chaos engineering practices
- Add real user monitoring (RUM)
- Build predictive failure detection

---

## 8. Constraints & Trade-offs

**Time Constraints**:
- Focused on critical paths only
- Lightweight approach for 24-hour window
- Expanded documentation over execution

**Service Constraints**:
- Public APIs limit testing scope
- Cannot perform aggressive load testing
- Trust assumptions about production behavior

**Trade-offs Made**:
- Documented approach vs. actual load testing
- Representative samples vs. exhaustive coverage
- Practical metrics vs. academic completeness

---

**End of Performance & Resilience Plan**

