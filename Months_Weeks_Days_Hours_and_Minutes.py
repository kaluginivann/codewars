# Given a number of minutes, translate it into a readible human timestamp.

# For example: 100 minutes equals "1 hour 40 minutes" And: 52874 minutes equals "1 month 1 week 1 day 17 hours 14 minutes"

# Given that each month has 28 days.

# The largest amount of minutes you'll have to test for is under a year so you'll have to translate it to Months, Weeks, Days, Hours and Minutes.

def minutes_to_text(minutes: int) -> str:
    units = [
        ("month", 28 * 24 * 60),
        ("week", 7 * 24 * 60),
        ("day", 24 * 60),
        ("hour", 60),
        ("minute", 1)
    ]
    
    parts = []
    for name, unit_minutes in units:
        count, minutes = divmod(minutes, unit_minutes)
        if count:
            parts.append(f"{count} {name}{'s' if count > 1 else ''}")
    
    return " ".join(parts) if parts else "0 minutes"