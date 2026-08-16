"""Shared helpers for the set 1 and set 2 practice notebooks.

The notebooks re-implemented the same handful of routines (reversing text,
palindrome and prime checks, factorial, digit sums, Armstrong and leap year
checks, ...) several times each. Those implementations live here once so the
notebook cells only have to read input and print the result.
"""

from typing import Any, Dict, Iterable, Iterator, List, Sequence

VOWELS = "aeiouAEIOU"


def reverse_text(text: str) -> str:
    """Return ``text`` reversed."""
    return text[::-1]


def reverse_number(number: int) -> int:
    """Return the digits of ``number`` reversed, keeping its sign."""
    sign = -1 if number < 0 else 1
    return sign * int(reverse_text(str(abs(number))))


def is_palindrome(text: str) -> bool:
    """Return True when ``text`` reads the same forwards and backwards."""
    return text == reverse_text(text)


def factorial(n: int) -> int:
    """Return ``n!`` for a non-negative ``n``."""
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Return True when ``n`` is a prime number."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def digit_sum(number: int) -> int:
    """Return the sum of the digits of ``number``."""
    return sum(int(digit) for digit in str(abs(number)))


def is_armstrong(number: int) -> bool:
    """Return True when ``number`` equals the sum of its digits raised to the digit count."""
    digits = str(number)
    return number == sum(int(digit) ** len(digits) for digit in digits)


def is_leap_year(year: int) -> bool:
    """Return True when ``year`` is a leap year in the Gregorian calendar."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def count_vowels(text: str) -> int:
    """Return the number of vowels in ``text``."""
    return sum(1 for character in text if character in VOWELS)


def remove_duplicates(items: Iterable[Any]) -> List[Any]:
    """Return the items of ``items`` without duplicates, keeping the first occurrence."""
    unique: List[Any] = []
    for item in items:
        if item not in unique:
            unique.append(item)
    return unique


def fibonacci(terms: int) -> List[int]:
    """Return the first ``terms`` numbers of the Fibonacci sequence."""
    sequence: List[int] = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def longest_word(sentence: str) -> str:
    """Return the longest whitespace separated word of ``sentence``."""
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


def are_anagrams(first: str, second: str) -> bool:
    """Return True when both strings use the same letters, ignoring case and spaces."""
    return sorted(normalise(first)) == sorted(normalise(second))


def normalise(text: str) -> str:
    """Return ``text`` lowercased and without spaces."""
    return text.replace(" ", "").lower()


def to_binary(number: int) -> str:
    """Return the binary representation of a non-negative ``number``."""
    if number < 0:
        raise ValueError("to_binary expects a non-negative number")
    if number == 0:
        return "0"
    digits = ""
    while number > 0:
        digits = str(number % 2) + digits
        number //= 2
    return digits


def swap_first_last(text: str) -> str:
    """Return ``text`` with its first and last characters swapped."""
    if len(text) < 2:
        return text
    return text[-1] + text[1:-1] + text[0]


def sign_label(number: int, labels: Sequence[str] = ("positive", "negative", "zero")) -> str:
    """Return the label describing whether ``number`` is positive, negative or zero."""
    positive, negative, zero = labels
    if number > 0:
        return positive
    if number < 0:
        return negative
    return zero


def numbers(start: int, stop: int, step: int = 1) -> Iterator[int]:
    """Yield the numbers from ``start`` up to and including ``stop``."""
    return iter(range(start, stop + 1, step))


def even_numbers(count: int) -> List[int]:
    """Return the first ``count`` positive even numbers."""
    return [2 * i for i in range(1, count + 1)]


def join_numbers(values: Iterable[Any], separator: str = " ") -> str:
    """Return ``values`` rendered as a single separator delimited string."""
    return separator.join(str(value) for value in values)


def describe_types(values: Dict[str, Any]) -> List[str]:
    """Return one ``name = value (type)`` line per entry of ``values``."""
    return [f"{name} = {value} ({type(value).__name__})" for name, value in values.items()]
