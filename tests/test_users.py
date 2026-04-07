# tests/test_users.py
# Tests for /users endpoint of JSONPlaceholder API

from utils.helpers import get, assert_status, assert_response_time


class TestGetUsers:

    def test_get_all_users_status(self):
        """GET /users should return 200 OK."""
        response = get("/users")
        assert_status(response, 200)

    def test_get_all_users_returns_list(self):
        """GET /users should return a list of 10 users."""
        response = get("/users")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 10

    def test_get_single_user_schema(self):
        """GET /users/1 should return correct fields including nested objects."""
        response = get("/users/1")
        data = response.json()

        # Top-level fields
        assert "id" in data
        assert "name" in data
        assert "email" in data
        assert "username" in data

        # Nested fields
        assert "address" in data
        assert "city" in data["address"]

        assert "company" in data
        assert "name" in data["company"]

    def test_user_email_format(self):
        """All user emails should contain '@'."""
        response = get("/users")
        users = response.json()
        for user in users:
            assert "@" in user["email"], f"Invalid email: {user['email']}"

    def test_get_user_response_time(self):
        """GET /users should respond within 3 seconds."""
        response = get("/users")
        assert_response_time(response, max_seconds=3)

    def test_get_user_todos(self):
        """GET /users/1/todos should return todos for user 1."""
        response = get("/users/1/todos")
        assert_status(response, 200)
        data = response.json()

        assert isinstance(data, list)
        assert len(data) > 0

        # Each todo should have these fields
        for todo in data:
            assert "id" in todo
            assert "title" in todo
            assert "completed" in todo
            assert isinstance(todo["completed"], bool)
