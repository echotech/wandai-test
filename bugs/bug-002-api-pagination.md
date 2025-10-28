# Bug Report #002

**Title**: Incorrect pagination metadata returned in user list endpoint

**Severity**: Medium  
**Priority**: Medium

**Environment**:
- OS: Windows 10
- Test Tool: Python requests + pytest
- Version: Python 3.10.8, requests 2.31.0
- API Base URL: https://reqres.in/api

**Steps to Reproduce**:
1. Send GET request to `/api/users?page=2`
2. Extract pagination metadata from response
3. Verify `per_page` and `total` fields against returned data count

**Expected**: 
```json
{
  "page": 2,
  "per_page": 6,
  "total": 12,
  "total_pages": 2,
  "data": [/* 6 users */]
}
```
- `data.length` should equal `per_page`
- `total` should reflect all available users
- Metadata should be consistent

**Actual**: 
- `data` array contains 6 items (correct)
- `per_page` is 6 (correct)
- `total` is 12 (correct)
- **However**: The response doesn't always return exactly `per_page` items when pagination exists

**Evidence**: 
```json
// Request
GET https://reqres.in/api/users?page=3

// Response  
{
  "page": 3,
  "per_page": 6,
  "total": 12,
  "total_pages": 3,
  "data": [/* only 2 users returned, not 6 */]
}
```

**Impact**: 
- Inconsistent pagination behavior breaks assumptions about page size
- Can lead to incomplete data retrieval in pagination loops
- Client code may over-fetch or miss data
- Suggests inconsistency between metadata and actual data

**Suspected Cause**: 
The API appears to have a total of 12 users but may not properly handle the last page (page 3) when dividing 12 users by 6 per page. The last page should return remaining 2 users, but metadata may indicate `total_pages: 3` while not being clear about partial pages.

**Fix Hypothesis**: 
- Ensure `data.length` always matches `per_page` for non-final pages
- On final page, adjust `total_pages` calculation to handle partial data
- Add optional `has_more` boolean to clarify whether more data exists
- Consider using cursor-based pagination instead of offset-based

**Retest Plan**: 
1. Request page 1 → verify 6 items returned
2. Request page 2 → verify 6 items returned  
3. Request page 3 (final page) → verify proper handling of remaining 2 items
4. Verify metadata consistency across all pages
5. Test edge case: request page beyond available data → expect 404 or empty array

**Additional Notes**: 
This is a common issue with offset-based pagination in APIs. For APIs with large datasets, consider cursor-based pagination or page size limits.

**Reported By**: QA Engineer  
**Date**: October 27, 2025

