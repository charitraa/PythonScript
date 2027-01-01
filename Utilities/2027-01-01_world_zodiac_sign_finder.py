"""
World Zodiac Sign Finder

This script determines a person's Western Zodiac sign based on their birth
month and day. It is designed to be beginner-friendly, utilizing basic
conditional statements, dictionaries, and functions.
"""

def get_zodiac_sign(month: int, day: int) -> str:
    """
    Determines the Zodiac sign for a given month and day.
    
    Parameters:
    month (int): The birth month (1-12)
    day (int): The birth day (1-31)
    
    Returns:
    str: The name of the zodiac sign, or an error message if the date is invalid.
    """
    # Validate month
    if not (1 <= month <= 12):
        return "Invalid month. Please enter a value between 1 and 12."

    # Validate day roughly based on month
    days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if not (1 <= day <= days_in_month[month - 1]):
        return f"Invalid day for the given month."

    # Define zodiac date ranges using tuples of (start_month, start_day)
    # Each sign starts on a specific month and day and ends just before the next.
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "Pisces"
    
    return "Unknown sign"


if __name__ == "__main__":
    # Example usage
    print("--- World Zodiac Sign Finder ---")
    
    # Test cases
    test_birthdays = [
        (4, 12),  # April 12
        (8, 5),   # August 5
        (11, 1),  # November 1
        (1, 15)   # January 15
    ]
    
    for m, d in test_birthdays:
        sign = get_zodiac_sign(m, d)
        print(f"Birthday: {m}/{d} -> Zodiac Sign: {sign}")

    print("\n--- Interactive Mode ---")
    try:
        user_month = int(input("Enter your birth month (1-12): "))
        user_day = int(input("Enter your birth day (1-31): "))
        
        result = get_zodiac_sign(user_month, user_day)
        print(f"Your Zodiac sign is: {result}")
        
    except ValueError:
        print("Please enter valid whole numbers for month and day.")
