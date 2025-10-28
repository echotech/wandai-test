"""
Tests for jsonplaceholder API
Public API testing without authentication requirements
"""
import pytest
import requests
import time
import jsonschema
from jsonschema import validate


BASE_URL = "https://jsonplaceholder.typicode.com"


def make_request_with_retry(method, url, max_retries=3, **kwargs):
    """Make HTTP request with exponential backoff for rate limiting."""
    retry_delays = [0, 1, 2]
    
    for attempt in range(max_retries):
        try:
            response = method(url, **kwargs)
            
            if response.status_code in [429, 503]:
                if attempt < max_retries - 1:
                    time.sleep(retry_delays[attempt] if attempt < len(retry_delays) else 2)
                    continue
            else:
                time.sleep(0.5)
                return response
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                time.sleep(retry_delays[attempt] if attempt < len(retry_delays) else 2)
                continue
            raise
    
    return response


@pytest.mark.regression
def test_get_posts():
    """TC-API-009: GET all posts"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    
    if len(data) > 0:
        post = data[0]
        assert 'id' in post
        assert 'userId' in post
        assert 'title' in post
        assert 'body' in post


def test_get_single_post():
    """Get a specific post by ID"""
    post_id = 1
    
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/{post_id}")
    
    assert response.status_code == 200
    data = response.json()
    
    assert data['id'] == post_id
    assert 'title' in data
    assert 'body' in data
    assert 'userId' in data


def test_create_post():
    """Create a new post"""
    payload = {
        "title": "QA Test Post",
        "body": "This is a test post created by QA automation",
        "userId": 1
    }
    
    response = make_request_with_retry(requests.post, f"{BASE_URL}/posts", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    
    assert data['title'] == payload['title']
    assert data['body'] == payload['body']
    assert data['userId'] == payload['userId']
    assert 'id' in data


def test_update_post():
    """Update an existing post"""
    post_id = 1
    payload = {
        "title": "Updated QA Test Post",
        "body": "Updated test content",
        "userId": 1
    }
    
    response = make_request_with_retry(requests.put, f"{BASE_URL}/posts/{post_id}", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    
    assert data['title'] == payload['title']
    assert data['body'] == payload['body']


def test_delete_post():
    """Delete a post"""
    post_id = 1
    
    response = make_request_with_retry(requests.delete, f"{BASE_URL}/posts/{post_id}")
    
    assert response.status_code == 200


def test_get_comments_for_post():
    """Get comments associated with a specific post"""
    post_id = 1
    
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/{post_id}/comments")
    
    assert response.status_code == 200
    comments = response.json()
    
    assert isinstance(comments, list)
    
    if len(comments) > 0:
        comment = comments[0]
        assert 'id' in comment
        assert 'postId' in comment
        assert 'email' in comment
        assert 'body' in comment


def test_get_users():
    """Get all users"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/users")
    
    assert response.status_code == 200
    users = response.json()
    
    assert isinstance(users, list)
    assert len(users) > 0
    
    user = users[0]
    assert 'id' in user
    assert 'email' in user
    assert 'name' in user
    assert 'username' in user


def test_get_user_by_id():
    """Get a specific user by ID"""
    user_id = 1
    
    response = make_request_with_retry(requests.get, f"{BASE_URL}/users/{user_id}")
    
    assert response.status_code == 200
    user = response.json()
    
    assert user['id'] == user_id
    assert 'name' in user
    assert 'email' in user
    assert 'address' in user
    assert 'phone' in user


@pytest.mark.negative
def test_get_invalid_post_id():
    """Test with very large post ID"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/999999")
    
    # jsonplaceholder returns 404 for non-existent posts
    assert response.status_code == 404


def test_content_type_header():
    """Verify API returns proper content-type header"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/1")
    
    assert response.status_code == 200
    assert 'application/json' in response.headers.get('content-type', '')
    assert 'charset' in response.headers.get('content-type', '')

def test_response_time_performance():
    """Verify API response time is reasonable"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/1")
    
    assert response.status_code == 200
    # Response should be fast (< 2 seconds)
    assert response.elapsed.total_seconds() < 2.0


def test_schema_validation_posts():
    """Validate posts API response schema"""
    response = make_request_with_retry(requests.get, f"{BASE_URL}/posts/1")
    
    schema = {
        "type": "object",
        "required": ["id", "userId", "title", "body"],
        "properties": {
            "id": {"type": "number"},
            "userId": {"type": "number"},
            "title": {"type": "string"},
            "body": {"type": "string"}
        }
    }
    
    validate(instance=response.json(), schema=schema)


