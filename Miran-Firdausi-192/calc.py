"""Simple calculator functions used by the CLI and tests.

Functions implemented:
- add(*args)
- subtract(a, b)
- multiply(*args)
- divide(a, b)
- power(a, b)
- mod(a, b)

All functions raise clear Python exceptions for invalid input (for example,
ZeroDivisionError for division/mod by zero).
"""

from typing import Union

Number = Union[int, float]


def add(*args: Number) -> Number:
    """Return the sum of all arguments. Raise ValueError if no arguments provided."""
    if len(args) == 0:
        raise ValueError("add() requires at least one argument")
    return sum(args)


def subtract(a: Number, b: Number) -> Number:
    """Return a - b."""
    return a - b


def multiply(*args: Number) -> Number:
    """Return the product of all arguments. At least one arg is required."""
    if len(args) == 0:
        raise ValueError("multiply() requires at least one argument")
    prod = 1
    for x in args:
        prod *= x
    return prod


def divide(a: Number, b: Number) -> float:
    """Return a / b. Raises ZeroDivisionError when b == 0."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def power(a: Number, b: Number) -> Number:
    """Return a raised to the power b."""
    return a**b


def mod(a: int, b: int) -> int:
    """Return a % b. Raises ZeroDivisionError when b == 0."""
    if b == 0:
        raise ZeroDivisionError("modulo by zero")
    return a % b
