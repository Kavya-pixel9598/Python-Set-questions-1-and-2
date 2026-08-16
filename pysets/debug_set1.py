"""Corrected versions of the set 1 debugging questions."""


def count_up_to(n):
    """Return the numbers range(n) produces."""
    return list(range(n))


def add_int_and_numeric_string(number, text):
    """Add a number and a numeric string after converting the string."""
    return number + int(text)


def add_numbers(a, b):
    return a + b


def element_at(items, index):
    """Return items[index], raising IndexError when out of range."""
    return items[index]


def divide(a, b):
    """Divide a by b, rejecting a zero divisor."""
    if b == 0:
        raise ZeroDivisionError("numbers cannot be divided by zero")
    return a / b


def format_name_and_age(name, age):
    """Return the multi line name/age text from the notebook."""
    return f"Name: {name}\nAge: {age}"


def describe_x(x):
    """Return the branch taken by the notebook's if/else on x."""
    if x == 5:
        return "x is 5"
    return "x is 10"


def greet(name):
    """Return the greeting for name."""
    return "Hello, " + name


def classify_number(number):
    """Return the positive/negative wording used by the notebook."""
    if number > 0:
        return "Number is Positive"
    return "Number is Negative"
