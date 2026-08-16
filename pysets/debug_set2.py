"""Corrected versions of the set 2 debugging questions."""

import math


def square_root(value):
    """Return the square root of value using the math module."""
    return math.sqrt(value)


def add_five(x):
    """Return x increased by five."""
    return x + 5


def describe_if_ten(x):
    """Return the notebook's message only when x equals 10."""
    if x == 10:
        return "x is 10"
    return None


def sorted_numbers(numbers):
    """Return a sorted copy of numbers, leaving the input untouched."""
    ordered = list(numbers)
    ordered.sort()
    return ordered


def square(n):
    return n * n


def replace_in_tuple(values, index, value):
    """Return a new tuple with the item at index replaced."""
    items = list(values)
    items[index] = value
    return tuple(items)


def introduce(name, age):
    """Return the printf style introduction with both placeholders filled."""
    return "My name is %s and I am %d years old" % (name, age)  # noqa: UP031


def lists_are_equal(first, second):
    """Compare two lists by value rather than by identity."""
    return first == second


def count_down_from(start, stop):
    """Return the numbers from start down to just after stop."""
    return list(range(start, stop, -1))


def student_field(student, field):
    """Look a field up in the student dictionary using a string key."""
    return student[field]


def floor_divide(a, b):
    return a // b
