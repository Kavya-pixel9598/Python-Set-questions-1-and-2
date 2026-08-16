"""Solutions for the set 1 coding questions."""


def numbers_up_to(n):
    """Return the numbers from 1 to n."""
    return list(range(1, n + 1))


def first_even_numbers(count):
    """Return the first `count` positive even numbers."""
    return [i for i in range(2, 2 * count + 1) if i % 2 == 0]


def sum_up_to(n):
    """Return the sum of the numbers from 1 to n."""
    return sum(range(1, n + 1))


def factorial(n):
    """Return n! computed iteratively."""
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


def is_prime(n):
    """Return True when n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def describe_prime(n):
    """Return the sentence printed by the notebook for n."""
    if is_prime(n):
        return f"{n} is a prime number"
    return f"{n} is not a prime number"
