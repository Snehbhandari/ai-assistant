import random
from datetime import datetime, timedelta

def check_availability(date_str: str) -> bool:
    """
    Mock checking if a date is available.
    Returns True/False randomly for demo purposes.
    """
    # Simulate DB lookup
    return random.choice([True, True, False])

def get_next_available_slot():
    """Returns the next available slot."""
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow.strftime("%Y-%m-%d 09:00 AM")
