"""
Utility functions for systeme.io AI Agent
"""

from datetime import datetime, timedelta
from typing import Optional


def parse_date(date_str: str) -> Optional[datetime]:
    """
    Parse a date string into a datetime object
    
    Args:
        date_str: Date string in various formats
        
    Returns:
        datetime object or None if parsing fails
    """
    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%Y%m%d"
    ]
    
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    
    return None


def get_date_range(period: str = "last_30_days") -> tuple:
    """
    Get a date range for common periods
    
    Args:
        period: Period description (e.g., "last_7_days", "last_30_days", "this_month")
        
    Returns:
        Tuple of (start_date, end_date) as strings in YYYY-MM-DD format
    """
    today = datetime.now()
    
    if period == "today":
        start = today
        end = today
    elif period == "yesterday":
        start = today - timedelta(days=1)
        end = start
    elif period == "last_7_days":
        start = today - timedelta(days=7)
        end = today
    elif period == "last_30_days":
        start = today - timedelta(days=30)
        end = today
    elif period == "this_month":
        start = today.replace(day=1)
        end = today
    elif period == "last_month":
        first_day_this_month = today.replace(day=1)
        last_month_end = first_day_this_month - timedelta(days=1)
        start = last_month_end.replace(day=1)
        end = last_month_end
    else:
        # Default to last 30 days
        start = today - timedelta(days=30)
        end = today
    
    return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")


def format_contact_name(first_name: Optional[str], last_name: Optional[str]) -> str:
    """
    Format a contact's full name
    
    Args:
        first_name: First name
        last_name: Last name
        
    Returns:
        Formatted full name
    """
    if first_name and last_name:
        return f"{first_name} {last_name}"
    elif first_name:
        return first_name
    elif last_name:
        return last_name
    else:
        return ""


def validate_email(email: str) -> bool:
    """
    Basic email validation
    
    Args:
        email: Email address to validate
        
    Returns:
        True if email appears valid
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
