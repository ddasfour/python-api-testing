# utils/helpers.py
# Reusable helper functions for API tests

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get(endpoint):
    """Send a GET request and return the response."""
    return requests.get(f"{BASE_URL}{endpoint}", timeout=10)


def post(endpoint, payload):
    """Send a POST request with a JSON payload and return the response."""
    return requests.post(f"{BASE_URL}{endpoint}", json=payload, timeout=10)


def assert_status(response, expected_status):
    """Assert that the response status code matches expected."""
    assert response.status_code == expected_status, (
        f"Expected {expected_status}, got {response.status_code}"
    )


def assert_response_time(response, max_seconds=3):
    """Assert that the response time is within acceptable limits."""
    elapsed = response.elapsed.total_seconds()
    assert elapsed < max_seconds, (
        f"Response too slow: {elapsed:.2f}s (limit: {max_seconds}s)"
    )
