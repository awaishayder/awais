"""
Unit tests for systeme.io API Client
"""

import pytest
from unittest.mock import Mock, patch
from api_client import SystemeIOClient


class TestSystemeIOClient:
    """Test cases for SystemeIOClient"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.api_key = "test_api_key"
        self.client = SystemeIOClient(self.api_key)
    
    def teardown_method(self):
        """Teardown test fixtures"""
        self.client.close()
    
    def test_initialization(self):
        """Test client initialization"""
        assert self.client.api_key == self.api_key
        assert self.client.BASE_URL == "https://api.systeme.io"
    
    @patch('httpx.Client.request')
    def test_get_contacts(self, mock_request):
        """Test getting contacts"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'{"contacts": []}'
        mock_response.json.return_value = {"contacts": []}
        mock_request.return_value = mock_response
        
        result = self.client.get_contacts(limit=10)
        
        assert result == {"contacts": []}
        mock_request.assert_called_once()
    
    @patch('httpx.Client.request')
    def test_create_contact(self, mock_request):
        """Test creating a contact"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'{"email": "test@example.com"}'
        mock_response.json.return_value = {"email": "test@example.com"}
        mock_request.return_value = mock_response
        
        result = self.client.create_contact(email="test@example.com")
        
        assert result["email"] == "test@example.com"
        mock_request.assert_called_once()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
