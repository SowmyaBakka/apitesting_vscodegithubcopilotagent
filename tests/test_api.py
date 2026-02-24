import pytest
import requests


class TestAPIEndpoints:
    """Test cases for API endpoints"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for tests"""
        self.base_url = "https://jsonplaceholder.typicode.com"

    def test_response_status_code(self):
        """Test that API returns a valid status code (200)"""
        response = requests.get(f"{self.base_url}/posts/1")
        assert response.status_code == 200


    def test_response_body_not_empty(self):
        """Test that API response body is not empty"""
        response = requests.get(f"{self.base_url}/posts/1")
        assert response.text != ""
        assert len(response.json()) > 0
