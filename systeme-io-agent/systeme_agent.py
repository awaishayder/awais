"""
systeme.io AI Agent

This module provides an AI-powered agent that uses natural language
to interact with the systeme.io API.
"""

import json
from typing import Optional, Dict, Any, List
from openai import OpenAI
from dotenv import load_dotenv
import os

from api_client import SystemeIOClient


# Define available tools for the AI agent
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_contacts",
            "description": "Get a list of contacts from systeme.io",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {"type": "integer", "description": "Maximum number of contacts to return", "default": 50},
                    "offset": {"type": "integer", "description": "Number of contacts to skip", "default": 0}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_contact",
            "description": "Create a new contact in systeme.io",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {"type": "string", "description": "Contact email address"},
                    "firstName": {"type": "string", "description": "Contact first name"},
                    "lastName": {"type": "string", "description": "Contact last name"},
                    "tags": {"type": "array", "items": {"type": "string"}, "description": "List of tag names to apply"}
                },
                "required": ["email"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_contacts",
            "description": "Search for contacts by email or name",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query (email or name)"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_tags",
            "description": "Get all tags from systeme.io",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_tag",
            "description": "Create a new tag in systeme.io",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Tag name"},
                    "color": {"type": "string", "description": "Tag color in hex format", "default": "#3498db"}
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_funnels",
            "description": "Get all funnels from systeme.io",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_campaigns",
            "description": "Get all email campaigns from systeme.io",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_campaign",
            "description": "Create a new email campaign",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Campaign name"},
                    "subject": {"type": "string", "description": "Email subject line"}
                },
                "required": ["name", "subject"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_forms",
            "description": "Get all forms from systeme.io",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stats",
            "description": "Get analytics statistics for a date range",
            "parameters": {
                "type": "object",
                "properties": {
                    "start_date": {"type": "string", "description": "Start date (YYYY-MM-DD)"},
                    "end_date": {"type": "string", "description": "End date (YYYY-MM-DD)"}
                },
                "required": ["start_date", "end_date"]
            }
        }
    }
]


class SystemeIOAgent:
    """AI Agent for systeme.io integration"""
    
    def __init__(self, api_key: Optional[str] = None, openai_api_key: Optional[str] = None):
        """
        Initialize the AI agent
        
        Args:
            api_key: systeme.io API key (or set SYSTEME_IO_API_KEY env var)
            openai_api_key: OpenAI API key (or set OPENAI_API_KEY env var)
        """
        # Load environment variables
        load_dotenv()
        
        self.api_key = api_key or os.getenv("SYSTEME_IO_API_KEY")
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        
        if not self.api_key:
            raise ValueError("systeme.io API key is required. Set SYSTEME_IO_API_KEY environment variable.")
        
        if not self.openai_api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
        
        # Initialize clients
        self.client = SystemeIOClient(self.api_key)
        self.llm = OpenAI(api_key=self.openai_api_key)
        
        # System prompt for the agent
        self.system_prompt = """You are an AI assistant that helps users manage their systeme.io account.
You can help with:
- Managing contacts (add, search, view)
- Managing tags (create, view)
- Managing funnels and pages
- Managing email campaigns
- Getting analytics and statistics

Always be helpful and concise. When you need to make API calls, use the available tools.
If the user asks something you can't do, politely explain the limitation."""
    
    def _execute_tool(self, name: str, arguments: Dict[str, Any]) -> Any:
        """
        Execute a tool function
        
        Args:
            name: Tool name
            arguments: Tool arguments
            
        Returns:
            Tool execution result
        """
        try:
            if name == "get_contacts":
                return self.client.get_contacts(
                    limit=arguments.get("limit", 50),
                    offset=arguments.get("offset", 0)
                )
            elif name == "create_contact":
                return self.client.create_contact(**arguments)
            elif name == "search_contacts":
                return self.client.search_contacts(arguments["query"])
            elif name == "get_tags":
                return self.client.get_tags()
            elif name == "create_tag":
                return self.client.create_tag(
                    name=arguments["name"],
                    color=arguments.get("color", "#3498db")
                )
            elif name == "get_funnels":
                return self.client.get_funnels()
            elif name == "get_campaigns":
                return self.client.get_campaigns()
            elif name == "create_campaign":
                return self.client.create_campaign(**arguments)
            elif name == "get_forms":
                return self.client.get_forms()
            elif name == "get_stats":
                return self.client.get_stats(
                    start_date=arguments["start_date"],
                    end_date=arguments["end_date"]
                )
            else:
                return {"error": f"Unknown tool: {name}"}
        except Exception as e:
            return {"error": str(e)}
    
    def execute(self, user_message: str) -> str:
        """
        Execute a user request
        
        Args:
            user_message: User's natural language request
            
        Returns:
            Response message
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        # First call to get tool calls
        response = self.llm.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )
        
        assistant_message = response.choices[0].message
        
        # If there are tool calls, execute them
        if assistant_message.tool_calls:
            messages.append(assistant_message)
            
            # Execute each tool call
            for tool_call in assistant_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                result = self._execute_tool(function_name, function_args)
                
                # Add tool response to messages
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, default=str)
                })
            
            # Get final response after tool execution
            final_response = self.llm.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages
            )
            
            return final_response.choices[0].message.content
        else:
            # No tool calls needed, return direct response
            return assistant_message.content
    
    def chat(self, user_message: str) -> str:
        """
        Chat with the agent (alias for execute)
        
        Args:
            user_message: User's message
            
        Returns:
            Agent's response
        """
        return self.execute(user_message)
    
    def close(self):
        """Close the API client"""
        self.client.close()
    
    def __del__(self):
        try:
            self.close()
        except:
            pass


def main():
    """Main function for CLI usage"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python systeme_agent.py \"your request\"")
        print("Example: python systeme_agent.py \"Add contact john@example.com\"")
        sys.exit(1)
    
    user_request = " ".join(sys.argv[1:])
    
    try:
        agent = SystemeIOAgent()
        response = agent.execute(user_request)
        print(response)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
