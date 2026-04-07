# tests/test_posts.py
# Tests for /posts endpoint of JSONPlaceholder API

import pytest
from utils.helpers import get, post, assert_status, assert_response_time


class TestGetPosts:

    def test_get_all_posts_status(self):
        """GET /posts should return 200 OK."""
        response = get("/posts")
        assert_status(response, 200)

    def test_get_all_posts_returns_list(self):
        """GET /posts should return a list of 100 posts."""
        response = get("/posts")
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    def test_get_single_post_status(self):
        """GET /posts/1 should return 200 OK."""
        response = get("/posts/1")
        assert_status(response, 200)

    def test_get_single_post_schema(self):
        """GET /posts/1 should return correct JSON fields."""
        response = get("/posts/1")
        data = response.json()

        # Validate that all expected keys are present
        assert "id" in data
        assert "title" in data
        assert "body" in data
        assert "userId" in data

    def test_get_single_post_data_types(self):
        """Fields in a post should have correct data types."""
        response = get("/posts/1")
        data = response.json()

        assert isinstance(data["id"], int)
        assert isinstance(data["userId"], int)
        assert isinstance(data["title"], str)
        assert isinstance(data["body"], str)

    def test_get_post_response_time(self):
        """GET /posts/1 should respond within 3 seconds."""
        response = get("/posts/1")
        assert_response_time(response, max_seconds=3)


class TestCreatePost:

    def test_create_post_status(self):
        """POST /posts should return 201 Created."""
        payload = {
            "title": "Test Post",
            "body": "This is a test body",
            "userId": 1
        }
        response = post("/posts", payload)
        assert_status(response, 201)

    def test_create_post_returns_id(self):
        """POST /posts should return the created post with an ID."""
        payload = {
            "title": "My New Post",
            "body": "Content here",
            "userId": 1
        }
        response = post("/posts", payload)
        data = response.json()

        assert "id" in data, "Response should contain an ID"
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]


class TestPostsFiltering:

    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_filter_posts_by_user(self, user_id):
        """GET /posts?userId=X should return posts for that user."""
        response = get(f"/posts?userId={user_id}")
        assert_status(response, 200)
        data = response.json()

        assert len(data) > 0, f"Expected posts for userId={user_id}"
        for post_item in data:
            assert post_item["userId"] == user_id
