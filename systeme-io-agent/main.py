#!/usr/bin/env python3
"""
Main entry point for the systeme.io AI Agent

Usage:
    python main.py "Add a new contact john@example.com"
    python main.py "Show me all my contacts"
    python main.py "Create a tag called 'VIP Customer'"
"""

import sys
from systeme_agent import SystemeIOAgent


def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("=" * 60)
        print("systeme.io AI Agent")
        print("=" * 60)
        print("\nUsage: python main.py \"your request\"")
        print("\nExamples:")
        print('  python main.py "Add contact john@example.com"')
        print('  python main.py "Show me all my contacts"')
        print('  python main.py "Create a tag called VIP Customer"')
        print('  python main.py "List all my funnels"')
        print('  python main.py "Show my email campaigns"')
        print("\nMake sure to set your API keys in .env file:")
        print("  SYSTEME_IO_API_KEY=your_key")
        print("  OPENAI_API_KEY=your_key")
        print("=" * 60)
        sys.exit(1)
    
    user_request = " ".join(sys.argv[1:])
    
    print(f"\n🤔 Processing: {user_request}\n")
    
    try:
        agent = SystemeIOAgent()
        response = agent.execute(user_request)
        print(f"\n💬 {response}\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
