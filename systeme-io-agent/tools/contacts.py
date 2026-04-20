"""
Contact management tools for systeme.io AI Agent
"""

from typing import Dict, Any, List
from api_client import SystemeIOClient


class ContactTools:
    """Tools for managing contacts in systeme.io"""
    
    def __init__(self, client: SystemeIOClient):
        self.client = client
    
    def add_contact(self, email: str, first_name: str = None, last_name: str = None, 
                    tags: List[str] = None) -> Dict[str, Any]:
        """
        Add a new contact
        
        Args:
            email: Contact email
            first_name: Contact first name
            last_name: Contact last name
            tags: List of tag names
            
        Returns:
            Created contact data
        """
        data = {"email": email}
        if first_name:
            data["firstName"] = first_name
        if last_name:
            data["lastName"] = last_name
        if tags:
            data["tags"] = tags
        
        return self.client.create_contact(**data)
    
    def find_contact(self, query: str) -> Dict[str, Any]:
        """
        Find a contact by email or name
        
        Args:
            query: Search query
            
        Returns:
            Matching contacts
        """
        return self.client.search_contacts(query)
    
    def list_contacts(self, limit: int = 50) -> Dict[str, Any]:
        """
        List contacts
        
        Args:
            limit: Maximum number of contacts to return
            
        Returns:
            List of contacts
        """
        return self.client.get_contacts(limit=limit)
    
    def update_contact_tags(self, contact_id: int, tag_ids: List[int]) -> Dict[str, Any]:
        """
        Update contact tags
        
        Args:
            contact_id: Contact ID
            tag_ids: List of tag IDs to add
            
        Returns:
            Updated contact data
        """
        results = []
        for tag_id in tag_ids:
            result = self.client.add_tag_to_contact(contact_id, tag_id)
            results.append(result)
        return {"results": results}
