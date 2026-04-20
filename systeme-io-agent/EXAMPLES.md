# systeme.io AI Agent - Example Usage

This document provides examples of how to use the systeme.io AI Agent.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file with your API keys:
```bash
cp .env.example .env
```

Edit `.env` and add your keys:
```
SYSTEME_IO_API_KEY=your_systeme_io_api_key
OPENAI_API_KEY=your_openai_api_key
```

## Command Line Examples

### Contact Management

```bash
# Add a new contact
python main.py "Add a new contact john.doe@example.com"

# Add a contact with name
python main.py "Add John Doe with email john@example.com"

# Search for contacts
python main.py "Find all contacts with email @example.com"

# List contacts
python main.py "Show me my first 20 contacts"
```

### Tag Management

```bash
# Create a new tag
python main.py "Create a tag called 'VIP Customer'"

# View all tags
python main.py "List all my tags"
```

### Funnel Management

```bash
# List funnels
python main.py "Show me all my funnels"

# Get funnel details
python main.py "Get details for funnel 12345"
```

### Email Campaigns

```bash
# List campaigns
python main.py "Show my email campaigns"

# Create a campaign
python main.py "Create a campaign named 'Summer Sale' with subject '50% Off Everything!'"
```

### Analytics

```bash
# Get stats for last month
python main.py "Show me statistics for last month"

# Get this week's stats
python main.py "Get analytics for the last 7 days"
```

## Python API Examples

```python
from systeme_agent import SystemeIOAgent

# Initialize the agent
agent = SystemeIOAgent()

# Simple request
response = agent.execute("Add contact jane@example.com")
print(response)

# Complex request with multiple operations
response = agent.execute("""
    I want to create a new VIP customer. 
    Add Sarah Johnson with email sarah@example.com 
    and tag her as a VIP customer.
""")
print(response)

# Get information
response = agent.execute("How many contacts do I have?")
print(response)

# Analytics
response = agent.execute("Show me my performance stats for the last 30 days")
print(response)
```

## Interactive Mode (Coming Soon)

```python
from systeme_agent import SystemeIOAgent

agent = SystemeIOAgent()

print("Welcome to systeme.io AI Agent! Type 'quit' to exit.")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ['quit', 'exit', 'bye']:
        print("Goodbye!")
        break
    
    response = agent.chat(user_input)
    print(f"\nAssistant: {response}")
```

## Advanced Usage

### Custom Tools

You can extend the agent with custom tools by adding them to the TOOLS list in `systeme_agent.py`:

```python
TOOLS.append({
    "type": "function",
    "function": {
        "name": "custom_action",
        "description": "Description of what this tool does",
        "parameters": {
            "type": "object",
            "properties": {
                "param1": {"type": "string", "description": "Parameter description"}
            },
            "required": ["param1"]
        }
    }
})
```

Then implement the handler in `_execute_tool` method.

### Batch Operations

```python
from systeme_agent import SystemeIOAgent

agent = SystemeIOAgent()

# Process multiple requests
requests = [
    "List my contacts",
    "Show my tags",
    "Get my funnels"
]

for request in requests:
    print(f"\nRequest: {request}")
    response = agent.execute(request)
    print(f"Response: {response}")
```

## Error Handling

The agent handles errors gracefully:

```python
from systeme_agent import SystemeIOAgent

try:
    agent = SystemeIOAgent()
    response = agent.execute("Invalid request")
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"Error: {e}")
```

## Best Practices

1. **API Rate Limits**: Be mindful of systeme.io API rate limits when making bulk requests
2. **Error Handling**: Always handle potential errors in production code
3. **Security**: Never commit your `.env` file with real API keys
4. **Testing**: Use the test suite before deploying changes

## Troubleshooting

### Common Issues

1. **API Key Error**: Make sure your API keys are correctly set in `.env`
2. **Module Not Found**: Run `pip install -r requirements.txt`
3. **Rate Limiting**: Wait a few seconds between requests if you hit rate limits

### Getting Help

- Check the README.md for general information
- Review the source code for implementation details
- Contact systeme.io support for API-related issues
