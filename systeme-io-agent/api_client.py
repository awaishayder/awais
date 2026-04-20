"""
systeme.io API Client

This module provides a client for interacting with the systeme.io API.
Based on the standard systeme.io API documentation.

API Endpoints:
- Contacts: /api/contacts
- Tags: /api/tags
- Funnels: /api/funnels
- Campaigns: /api/campaigns
- Forms: /api/forms
"""

import httpx
from typing import Optional, Dict, Any, List
from pydantic import BaseModel


class SystemeIOClient:
    """Client for systeme.io API"""
    
    BASE_URL = "https://api.systeme.io"
    
    def __init__(self, api_key: str):
        """
        Initialize the systeme.io client
        
        Args:
            api_key: Your systeme.io API key
        """
        self.api_key = api_key
        self.client = httpx.Client(
            base_url=self.BASE_URL,
            headers={
                "X-API-Key": api_key,
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            timeout=30.0
        )
    
    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """
        Make an API request
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint
            **kwargs: Additional request parameters
            
        Returns:
            Response data as dictionary
            
        Raises:
            httpx.HTTPStatusError: If the request fails
        """
        try:
            response = self.client.request(method, endpoint, **kwargs)
            response.raise_for_status()
            return response.json() if response.content else {}
        except httpx.HTTPStatusError as e:
            raise Exception(f"API request failed: {e.response.status_code} - {e.response.text}")
        except httpx.RequestError as e:
            raise Exception(f"Request error: {str(e)}")
    
    # Contact Management
    
    def get_contacts(self, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        """
        Get list of contacts
        
        Args:
            limit: Maximum number of contacts to return
            offset: Number of contacts to skip
            
        Returns:
            List of contacts
        """
        return self._request(
            "GET",
            "/api/contacts",
            params={"limit": limit, "offset": offset}
        )
    
    def get_contact(self, contact_id: int) -> Dict[str, Any]:
        """
        Get a specific contact by ID
        
        Args:
            contact_id: The contact ID
            
        Returns:
            Contact data
        """
        return self._request("GET", f"/api/contacts/{contact_id}")
    
    def create_contact(self, email: str, **kwargs) -> Dict[str, Any]:
        """
        Create a new contact
        
        Args:
            email: Contact email address
            **kwargs: Additional contact fields (firstName, lastName, tags, etc.)
            
        Returns:
            Created contact data
        """
        data = {"email": email, **kwargs}
        return self._request("POST", "/api/contacts", json=data)
    
    def update_contact(self, contact_id: int, **kwargs) -> Dict[str, Any]:
        """
        Update an existing contact
        
        Args:
            contact_id: The contact ID
            **kwargs: Fields to update
            
        Returns:
            Updated contact data
        """
        return self._request("PUT", f"/api/contacts/{contact_id}", json=kwargs)
    
    def delete_contact(self, contact_id: int) -> bool:
        """
        Delete a contact
        
        Args:
            contact_id: The contact ID
            
        Returns:
            True if successful
        """
        self._request("DELETE", f"/api/contacts/{contact_id}")
        return True
    
    def search_contacts(self, query: str) -> Dict[str, Any]:
        """
        Search contacts by email or name
        
        Args:
            query: Search query
            
        Returns:
            Matching contacts
        """
        return self._request(
            "GET",
            "/api/contacts/search",
            params={"query": query}
        )
    
    # Tag Management
    
    def get_tags(self) -> Dict[str, Any]:
        """
        Get all tags
        
        Returns:
            List of tags
        """
        return self._request("GET", "/api/tags")
    
    def create_tag(self, name: str, color: str = "#3498db") -> Dict[str, Any]:
        """
        Create a new tag
        
        Args:
            name: Tag name
            color: Tag color (hex format)
            
        Returns:
            Created tag data
        """
        return self._request("POST", "/api/tags", json={"name": name, "color": color})
    
    def add_tag_to_contact(self, contact_id: int, tag_id: int) -> Dict[str, Any]:
        """
        Add a tag to a contact
        
        Args:
            contact_id: The contact ID
            tag_id: The tag ID
            
        Returns:
            Updated contact data
        """
        return self._request(
            "POST",
            f"/api/contacts/{contact_id}/tags/{tag_id}"
        )
    
    # Funnel Management
    
    def get_funnels(self) -> Dict[str, Any]:
        """
        Get all funnels
        
        Returns:
            List of funnels
        """
        return self._request("GET", "/api/funnels")
    
    def get_funnel(self, funnel_id: int) -> Dict[str, Any]:
        """
        Get a specific funnel
        
        Args:
            funnel_id: The funnel ID
            
        Returns:
            Funnel data
        """
        return self._request("GET", f"/api/funnels/{funnel_id}")
    
    # Email Campaign Management
    
    def get_campaigns(self) -> Dict[str, Any]:
        """
        Get all email campaigns
        
        Returns:
            List of campaigns
        """
        return self._request("GET", "/api/campaigns")
    
    def create_campaign(self, name: str, subject: str, **kwargs) -> Dict[str, Any]:
        """
        Create a new email campaign
        
        Args:
            name: Campaign name
            subject: Email subject
            **kwargs: Additional campaign settings
            
        Returns:
            Created campaign data
        """
        data = {"name": name, "subject": subject, **kwargs}
        return self._request("POST", "/api/campaigns", json=data)
    
    # Form Management
    
    def get_forms(self) -> Dict[str, Any]:
        """
        Get all forms
        
        Returns:
            List of forms
        """
        return self._request("GET", "/api/forms")
    
    def get_form_submissions(self, form_id: int) -> Dict[str, Any]:
        """
        Get form submissions
        
        Args:
            form_id: The form ID
            
        Returns:
            List of submissions
        """
        return self._request("GET", f"/api/forms/{form_id}/submissions")
    
    # Analytics
    
    def get_stats(self, start_date: str, end_date: str) -> Dict[str, Any]:
        """
        Get analytics statistics
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            
        Returns:
            Statistics data
        """
        return self._request(
            "GET",
            "/api/stats",
            params={"startDate": start_date, "endDate": end_date}
        )
    
    def close(self):
        """Close the HTTP client"""
        self.client.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
