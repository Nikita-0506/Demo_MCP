import math

def add(a: float, b: float) -> float:
    """Add two numbers"""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract b from a"""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b"""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


def percentage(part: float, total: float) -> float:
    """Calculate percentage"""
    if total == 0:
        raise ValueError("Total cannot be zero")
    return (part / total) * 100


def power(base: float, exponent: float) -> float:
    """Calculate power"""
    return base ** exponent


def square_root(value: float) -> float:
    """Calculate square root"""
    if value < 0:
        raise ValueError("Negative value not allowed")
    return math.sqrt(value)
