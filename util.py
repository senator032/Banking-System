"""
Utility functions for user input validation and PIN security.

This module provides functions for:
- Secure PIN hashing using SHA256
- Validated input collection (integers, floats, names, dates, emails)
- Menu display for user interaction
"""

from datetime import date, datetime
import hashlib


def hash_pin(pin):
    """
    Hash a PIN using SHA256 for secure storage.
    
    Args:
        pin (str): The PIN to hash (should be converted to string before calling)
    
    Returns:
        str: 64-character hexadecimal SHA256 hash of the PIN
    """
    return hashlib.sha256(pin.encode()).hexdigest()


def get_time():
    """
    Get current date and time as a formatted string.
    
    Returns:
        str: Current datetime in format 'Day, DD Month YYYY, HH:MM AM/PM'
    """
    return datetime.now().strftime('%A, %d %B %Y, %I:%M %p')


def get_int(word) -> int:
    """
    Get and validate integer input from user.
    
    Recursively prompts user until a valid integer is entered.
    
    Args:
        word (str): Description of what integer to request (used in prompt)
    
    Returns:
        int: Valid integer entered by user
    """
    try:
        a = int(input(f"\nEnter {word}: "))
        return a
    except ValueError:
        print(f"Invalid {word}")
        return get_int(word)


def get_float(word) -> float:
    """
    Get and validate positive float input from user.
    
    Recursively prompts user until a valid positive float is entered.
    Values must be greater than 0.
    
    Args:
        word (str): Description of what float to request (used in prompt)
    
    Returns:
        float: Valid positive float entered by user
    """
    try:
        a = float(input(f"\nEnter {word}: "))
        if a <= 0:
            print(f"Invalid {word}")
            return get_float(word)

        return a
    except ValueError:
        print(f"Invalid {word}")
        return get_float(word)


def get_name() -> str:
    """
    Get and validate user name input.
    
    Accepts only alphabetic characters and spaces. Recursively prompts
    user until a valid name is entered.
    
    Returns:
        str: Valid name entered by user
    """
    name = input("\nEnter name: ")
    if not name.replace(' ', '').isalpha():
        print("Invalid name")
        return get_name()
    return name


def get_dob() -> str:
    """
    Get and validate date of birth input.
    
    Expects format: day/month/year (e.g., 25/12/1990)
    Validates that the date is valid using Python's date class.
    Recursively prompts user until a valid date is entered.
    
    Returns:
        str: Valid date string in day/month/year format
    """
    dob = input("\nEnter your DOB(format: day/month/year))\n")
    check = dob.split("/")

    if len(check) != 3:
        print("Invalid DOB format")
        return get_dob()
    try:
        day = int(check[0])
        month = int(check[1])
        year = int(check[2])
        d = date(year, month, day)
        return dob
    except ValueError:
        print("Invalid DOB")
        return get_dob()


def get_email() -> str:
    """
    Get and validate email input.
    
    Performs basic validation by checking for '@' symbol.
    Recursively prompts user until a valid email is entered.
    
    Returns:
        str: Valid email address entered by user
    """
    email = input("\nEnter email: ")
    if '@' not in email:
        print("Invalid email")
        return get_email()
    return email


def print_menu():
    """Display the main menu options for the banking system."""
    print("\n1. Create Account")
    print("2. Login Account")
    print("3. Exit")


def print_inner_menu():
    """Display the menu options available to logged-in users."""
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transfer Money")
    print("5. Transaction History")
    print("6. Get Account Details")
    print("7. Delete Account")
    print("8. Exit")
