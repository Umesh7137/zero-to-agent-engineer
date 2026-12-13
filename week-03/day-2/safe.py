"""Functions that never crash. Catch the SPECIFIC exception each time.

    to_int(text, default=0)         text as a whole number, or default
    to_float(text, default=0.0)     text as a decimal, or default
    safe_divide(a, b)               a / b, or None if b is zero

    to_int("42")        -> 42
    to_int("abc")       -> 0
    to_int("abc", -1)   -> -1
    safe_divide(10, 0)  -> None

A bare "except:" fails a test. Name the exception you expect.
"""




def to_int(text, default=0):
    """Convert text into a whole number or return the default."""
    try:
        return int(text)
    except ValueError:
        return default


def to_float(text, default=0.0):
    """Convert text into a decimal number or return the default."""
    try:
        return float(text)
    except ValueError:
        return default


def safe_divide(a, b):
    """Divide a by b or return None if division by zero occurs."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


# Example usage
print(to_int("42"))
print(to_int("abc"))
print(to_int("abc", -1))

print(to_float("12.5"))
print(to_float("hello"))

print(safe_divide(10, 2))
print(safe_divide(10, 0))
