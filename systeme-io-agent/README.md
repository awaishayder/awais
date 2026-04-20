# systeme.io AI Agent

An AI-powered agent that integrates with systeme.io to ease user workflows and automate marketing tasks using natural language.

## Overview

This agent provides a natural language interface to interact with systeme.io's API, allowing users to:
- Manage contacts and leads
- Create and manage email campaigns
- Handle funnels and landing pages
- Automate marketing workflows
- Get insights and analytics

## Features

- **Natural Language Interface**: Describe what you want to do in plain English
- **API Integration**: Full integration with systeme.io REST API
- **Workflow Automation**: Automate repetitive marketing tasks
- **Smart Suggestions**: Get AI-powered recommendations for optimization
- **Tool-Based Architecture**: Extensible tool system for adding new capabilities

## Installation

```bash
cd systeme-io-agent
pip install -r requirements.txt
```

## Configuration

1. Get your API key from systeme.io (Account Settings > API)
2. Get an OpenAI API key from https://platform.openai.com
3. Copy `.env.example` to `.env`
4. Add your API keys to the `.env` file

```bash
cp .env.example .env
```

Edit `.env` and add:
```
SYSTEME_IO_API_KEY=your_systeme_io_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Command Line Interface

```bash
# Show help
python main.py

# Add a new contact
python main.py "Add a new contact john@example.com"

# Search for contacts
python main.py "Find contacts with email @example.com"

# List contacts
python main.py "Show me my first 20 contacts"

# Create a tag
python main.py "Create a tag called VIP Customer"

# List funnels
python main.py "Show me all my funnels"

# View campaigns
python main.py "Show my email campaigns"

# Get analytics
python main.py "Get statistics for the last 30 days"
```

### Python API

```python
from systeme_agent import SystemeIOAgent

# Initialize the agent
agent = SystemeIOAgent()

# Execute a request
response = agent.execute("Add contact jane@example.com")
print(response)

# Chat mode
response = agent.chat("How many contacts do I have?")
print(response)
```

## Available Tools

The agent comes with 10 built-in tools:

| Tool | Description |
|------|-------------|
| `get_contacts` | Retrieve list of contacts |
| `create_contact` | Add a new contact |
| `search_contacts` | Search contacts by email/name |
| `get_tags` | List all tags |
| `create_tag` | Create a new tag |
| `get_funnels` | List all funnels |
| `get_campaigns` | List email campaigns |
| `create_campaign` | Create a new campaign |
| `get_forms` | List all forms |
| `get_stats` | Get analytics statistics |

## Project Structure

```
systeme-io-agent/
├── main.py                 # CLI entry point
├── systeme_agent.py        # Main AI agent class
├── api_client.py           # systeme.io API client
├── tools/                  # Tool implementations
│   ├── __init__.py
│   └── contacts.py         # Contact management tools
├── utils/                  # Utility functions
│   ├── __init__.py
│   └── helpers.py          # Helper functions
├── tests/                  # Test files
│   ├── __init__.py
│   └── test_api_client.py  # API client tests
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── README.md              # This file
└── EXAMPLES.md            # Detailed usage examples
```

## API Reference

### SystemeIOClient

The `api_client.py` module provides a comprehensive client for the systeme.io API:

```python
from api_client import SystemeIOClient

client = SystemeIOClient(api_key="your_key")

# Contacts
client.get_contacts(limit=50, offset=0)
client.get_contact(contact_id)
client.create_contact(email, firstName, lastName, tags)
client.update_contact(contact_id, **kwargs)
client.delete_contact(contact_id)
client.search_contacts(query)

# Tags
client.get_tags()
client.create_tag(name, color)
client.add_tag_to_contact(contact_id, tag_id)

# Funnels
client.get_funnels()
client.get_funnel(funnel_id)

# Campaigns
client.get_campaigns()
client.create_campaign(name, subject, **kwargs)

# Forms
client.get_forms()
client.get_form_submissions(form_id)

# Analytics
client.get_stats(start_date, end_date)
```

### SystemeIOAgent

The AI agent wraps the API client with natural language understanding:

```python
from systeme_agent import SystemeIOAgent

agent = SystemeIOAgent(
    api_key="your_systeme_key",      # Optional, can use env var
    openai_api_key="your_openai_key"  # Optional, can use env var
)

# Execute a natural language request
response = agent.execute("Your request here")

# Close the connection when done
agent.close()
```

## Examples

See [EXAMPLES.md](EXAMPLES.md) for detailed usage examples including:
- Contact management workflows
- Tag organization
- Campaign creation
- Analytics queries
- Batch operations
- Error handling

## Testing

Run the test suite:

```bash
python -m pytest tests/ -v
```

## Troubleshooting

### Common Issues

1. **API Key Error**: Ensure both `SYSTEME_IO_API_KEY` and `OPENAI_API_KEY` are set in your `.env` file
2. **Module Not Found**: Run `pip install -r requirements.txt`
3. **Rate Limiting**: systeme.io may rate limit API calls; wait between bulk operations

### Getting Help

- Check [EXAMPLES.md](EXAMPLES.md) for usage patterns
- Review source code comments for implementation details
- Contact systeme.io support for API-specific issues

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
