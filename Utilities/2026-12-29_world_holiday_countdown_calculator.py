"""
World Holiday Countdown Calculator

This script calculates the number of days remaining until major world holidays
based on the current date. It uses only Python's built-in datetime module
and includes a helper function to handle holidays that occur annually.
"""

from datetime import date


def get_next_holiday_date(month: int, day: int) -> date:
    """Calculates the upcoming date for an annual holiday.

    If the holiday has already passed this year, it returns the date for next
    year.
    """
    today = date.today()
    try:
        holiday_this_year = date(today.year, month, day)
    except ValueError:
        # Handles edge cases like Leap Day (Feb 29) if needed,
        # though standard holidays usually avoid this.
        holiday_this_year = date(today.year, 3, 1)

    if holiday_this_year < today:
        # If the holiday already happened this year, target next year
        return date(today.year + 1, month, day)
    return holiday_this_year


def countdown_to_holidays():
    """Prints a sorted list of upcoming world holidays and the days remaining."""
    # Define a dictionary of popular world holidays with their (Month, Day)
    holidays = {
        "New Year's Day": (1, 1),
        "Valentine's Day": (2, 14),
        "Earth Day": (4, 22),
        "Halloween": (10, 31),
        "Christmas Day": (12, 25),
        "New Year's Eve": (12, 31),
    }

    today = date.today()
    print(f"Today's Date: {today.strftime('%B %d, %Y')}\n")
    print("--- Upcoming World Holiday Countdowns ---")

    # Calculate days remaining for each holiday
    holiday_countdowns = []
    for name, (month, day) in holidays.items():
        next_date = get_next_holiday_date(month, day)
        days_remaining = (next_date - today).days
        holiday_countdowns.append((days_remaining, name, next_date))

    # Sort holidays by the fewest days remaining
    holiday_countdowns.sort()

    # Display the results
    for days, name, h_date in holiday_countdowns:
        date_str = h_date.strftime("%B %d, %Y")
        print(f"{name} ({date_str}): {days} days away")


if __name__ == "__main__":
    countdown_to_holidays()
