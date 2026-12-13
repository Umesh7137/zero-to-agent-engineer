"""Functions that refuse bad input by raising ValueError.

    parse_age(text)     -> int, or raises ValueError
    parse_amount(text)  -> float, or raises ValueError

The messages are shown to a person, so they have to be exact:

    parse_age("abc")     -> ValueError("Age must be a whole number")
    parse_age("-5")      -> ValueError("Age must be between 0 and 130")
    parse_age("200")     -> ValueError("Age must be between 0 and 130")
    parse_age("30")      -> 30

    parse_amount("abc")  -> ValueError("Amount must be a number")
    parse_amount("-3")   -> ValueError("Amount cannot be negative")
    parse_amount("4.50") -> 4.5
"""



def parse_age(text):
    """Convert text to an age between 0 and 130."""
    try:
        age = int(text)
    except ValueError:
        raise ValueError("Age must be a whole number")

    if age < 0 or age > 130:
        raise ValueError("Age must be between 0 and 130")

    return age


def parse_amount(text):
    """Convert text to a non-negative amount."""
    try:
        amount = float(text)
    except ValueError:
        raise ValueError("Amount must be a number")

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    return amount


# Example usage
print(parse_age("30"))
print(parse_amount("4.50"))
