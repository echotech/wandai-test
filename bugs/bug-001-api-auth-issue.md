# Bug Report #001

**Title**: Authentication endpoint returns 200 OK for invalid credentials

**Severity**: High  
**Priority**: High

**Environment**:
- OS: Windows 10
- Browser/Agent: Python requests library
- Version: Python 3.10.8, requests 2.31.0
- API Base URL: https://reqres.in/api

**Steps to Reproduce**:
1. Send POST request to `/api/login` endpoint
2. Include invalid credentials in JSON payload:
   ```json
   {
     "email": "invalid@email.com",
     "password": "wrongpassword"
   }
   ```
3. Observe response

**Expected**: 
- HTTP status code: 400 (Bad Request) or 401 (Unauthorized)
- Error message indicating invalid credentials

**Actual**: 
- HTTP status code: 200 (OK)
- Response body: `{"error": "Missing password"}`
- No authentication failure indication

**Evidence**: 
```json
// Request
POST https://reqres.in/api/login
Content-Type: application/json

{
  "email": "invalid@email.com",
  "password": "wrongpassword"
}

// Response
HTTP/1.1 200 OK
{
  "error": "Missing password"
}
```

**Impact**: 
- Cannot distinguish between authentication failures and missing fields
- Security vulnerability: system appears to accept invalid credentials
- Breaks test expectations for negative authentication testing

**Suspected Cause**: 
The API seems to validate request structure (checking for password field presence) but doesn't properly authenticate credentials. The "Missing password" error suggests the email validation happens but password checking fails or is incomplete.

**Fix Hypothesis**: 
- Modify login endpoint to return 401 (Unauthorized) when credentials don't match any user
- Add distinct error messages for "user not found" vs "invalid password" scenarios
- Ensure HTTP status codes align with semantic meaning (2xx = success, 4xx = client error, 5xx = server error)

**Retest Plan**: 
1. Send request with non-existent user → expect 401
2. Send request with valid email but wrong password → expect 401
3. Send request with valid credentials → expect 200 with token
4. Verify error message clarity for debugging

**Additional Notes**: 
This appears to be a known limitation of the public test API (reqres.in) used for demonstration purposes. In production systems, proper authentication failure responses (401) should be enforced.

**Reported By**: QA Engineer  
**Date**: October 27, 2025

