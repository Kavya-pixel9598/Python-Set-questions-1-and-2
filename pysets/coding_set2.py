"""Solutions for the set 2 coding and scenario questions."""

VOWELS = "aeiouAEIOU"


def reverse_string(text):
    """Return text reversed."""
    return text[::-1]


def fibonacci(terms):
    """Return the first `terms` Fibonacci numbers starting at 0."""
    if terms < 0:
        raise ValueError("terms must not be negative")
    sequence = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def is_palindrome(text):
    """Return True when text reads the same backwards."""
    return text == text[::-1]


def count_vowels(text):
    """Return how many vowels text contains."""
    count = 0
    for character in text:
        if character in VOWELS:
            count += 1
    return count


def remove_duplicates(numbers):
    """Return numbers without duplicates, keeping the first occurrences."""
    unique = []
    for num in numbers:
        if num not in unique:
            unique.append(num)
    return unique


def dictionary_keys(mapping):
    """Return the keys of mapping as a list."""
    return list(mapping.keys())


def divisible_by_three(numbers):
    """Return the members of numbers that are divisible by 3."""
    return tuple(filter(lambda x: x % 3 == 0, numbers))


def is_leap_year(year):
    """Return True when year is a leap year."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def classify_transaction(amount):
    """Describe a transaction amount the way the banking scenario does."""
    if amount > 0:
        return "Positive (Deposit)"
    if amount < 0:
        return "Negative (Withdrawal)"
    return "Zero (No Transaction)"


def sum_of_digits(number):
    """Return the sum of the digits of a non-negative number."""
    digits = str(number)
    if not digits.isdigit():
        raise ValueError("number must be a non-negative integer")
    total = 0
    for digit in digits:
        total += int(digit)
    return total


def reverse_number(number):
    """Return the digits of a non-negative number in reverse order."""
    if number < 0:
        raise ValueError("number must not be negative")
    return int(str(number)[::-1])


def factorial_recursive(n):
    """Return n! computed recursively."""
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


def is_armstrong(number):
    """Return True when number equals the sum of its digits raised to the digit count."""
    text = str(number)
    digit_count = len(text)
    total = 0
    for digit in text:
        total += int(digit) ** digit_count
    return total == number


def swap_first_last(text):
    """Return text with its first and last characters swapped."""
    if len(text) < 2:
        return text
    return text[-1] + text[1:-1] + text[0]


def decimal_to_binary(number):
    """Return the binary representation of a non-negative number."""
    if number < 0:
        raise ValueError("number must not be negative")
    if number == 0:
        return "0"
    binary = ""
    while number > 0:
        binary = binary + str(number % 2)
        number = number // 2
    return binary[::-1]


def longest_word(sentence):
    """Return the longest whitespace separated word of sentence."""
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


def are_anagrams(first, second):
    """Return True when both strings are anagrams, ignoring case and spaces."""
    return _normalise(first) == _normalise(second)


def _normalise(text):
    return sorted(text.replace(" ", "").lower())
