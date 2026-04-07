# tests/test_edge_cases.py
# Tests for invalid inputs and edge cases

from utils.helpers import get, post, assert_status


class TestEdgeCases:

    def test_invalid_post_id_returns_404(self):
        """GET /posts/99999 should return 404 Not Found."""
        response = get("/posts/99999")
        assert_status(response, 404)

    def test_invalid_user_id_returns_404(self):
        """GET /users/99999 should return 404 Not Found."""
        response = get("/users/99999")
        assert_status(response, 404)

    def test_response_content_type_is_json(self):
        """Response Content-Type should be application/json."""
        response = get("/posts/1")
        content_type = response.headers.get("Content-Type", "")
        assert "application/json" in content_type, (
            f"Expected JSON content type, got: {content_type}"
        )

    def test_empty_post_payload_still_creates(self):
        """POST /posts with empty payload should still return 201."""
        response = post("/posts", {})
        assert_status(response, 201)

    def test_get_comments_for_post(self):
        """GET /posts/1/comments should return a list of comments."""
        response = get("/posts/1/comments")
        assert_status(response, 200)
        data = response.json()

        assert isinstance(data, list)
        assert len(data) > 0

        # Validate comment schema
        for comment in data:
            assert "id" in comment
            assert "email" in comment
            assert "body" in comment
            assert "@" in comment["email"]

    def test_headers_present_in_response(self):
        """Response should include standard HTTP headers."""
        response = get("/posts/1")
        assert "Content-Type" in response.headers
        assert "Content-Length" in response.headers or "Transfer-Encoding" in response.headers
