# Bug Report #003

**Title**: Rate limit headers missing in API responses

**Severity**: Low-Medium  
**Priority**: Low

**Environment**:
- OS: Windows 10
- Test Tool: Python requests + pytest
- Version: Python 3.10.8, requests 2.31.0
- API Base URL: https://jsonplaceholder.typicode.com

**Steps to Reproduce**:
1. Send multiple GET requests to `/posts` endpoint
2. Inspect response headers
3. Look for rate limit related headers such as:
   - `X-RateLimit-Limit`
   - `X-RateLimit-Remaining`
   - `X-RateLimit-Reset`
   - `Retry-After`

**Expected**: 
Response headers should include rate limit information:
```
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1635360000
Content-Type: application/json
```

**Actual**: 
```
HTTP/1.1 200 OK
Content-Type: application/json
```
- No rate limit headers present
- Cannot determine current rate limit status
- No indication of when rate limit resets

**Evidence**: 
```python
import requests

response = requests.get('https://jsonplaceholder.typicode.com/posts')

# Print headers
print(response.headers)
# Output: {'Content-Type': 'application/json', ...}
# Missing: X-RateLimit-*, Retry-After

# After 100 requests in quick succession
# Still no rate limit error or headers
response = requests.get('https://jsonplaceholder.typicode.com/posts')
# Status: 200 OK (no indication of rate limiting)
```

**Impact**: 
- Cannot programmatically determine remaining rate limit
- Users may hit rate limits unexpectedly without warning
- Test automation cannot adapt request patterns
- No visibility into API quota/limits
- Difficult to implement adaptive retry logic

**Suspected Cause**: 
The API may have rate limits enforced server-side but doesn't expose them via headers. Alternatively, the API may not implement rate limiting at all, or use a different mechanism (IP-based without headers).

**Fix Hypothesis**: 
- Add standard rate limit headers to all responses:
  - `X-RateLimit-Limit`: Total allowed requests per window
  - `X-RateLimit-Remaining`: Remaining requests in current window
  - `X-RateLimit-Reset`: Unix timestamp for window reset
- Return `429 Too Many Requests` with `Retry-After` header when limit exceeded
- Include rate limit info in API documentation
- Consider using adaptive rate limiting with visible quotas

**Retest Plan**: 
1. Send single request → check for rate limit headers
2. Send burst of 50 requests → monitor for header changes
3. Send enough requests to trigger limit → verify 429 response and Retry-After header
4. Wait for reset time → verify headers update accordingly
5. Update test automation to track and adapt to rate limits

**Additional Notes**: 
Rate limit visibility is crucial for API consumers to build resilient clients. This is particularly important for:
- Automated testing systems
- Background job processing
- Real-time applications
- Data synchronization systems

**Workaround**: 
Implement client-side rate limiting based on observed behavior or documented limits. Use exponential backoff for retries.

**Reported By**: QA Engineer  
**Date**: October 27, 2025

