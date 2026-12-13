"""Money calculations.

Define three functions. Do not print anything - return values.

    add_tax(amount, rate=0.08)      amount plus tax, rounded to 2dp
    apply_discount(price, percent)  price with percent taken off, rounded to 2dp
    split_bill(total, people)       each person's share, rounded to 2dp

    add_tax(100)            -> 108.0
    add_tax(100, 0.20)      -> 120.0
    apply_discount(50, 10)  -> 45.0
    split_bill(100, 3)      -> 33.33

Give each one a docstring.
"""




def add_tax(amount, rate=0.08):
    """Add tax to the amount and round to 2 decimal places."""
    return round(amount + (amount * rate), 2)


def apply_discount(price, percent):
    """Apply a percentage discount and round to 2 decimal places."""
    return round(price - (price * percent / 100), 2)


def split_bill(total, people):
    """Divide the total bill among people and round to 2 decimal places."""
    return round(total / people, 2)


# Example usage
print(add_tax(100))
print(add_tax(100, 0.20))
print(apply_discount(50, 10))
print(split_bill(100, 3))
