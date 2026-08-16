import pytest

from pysets import coding_set2


def test_reverse_string():
    assert coding_set2.reverse_string("hello") == "olleh"


def test_reverse_empty_string():
    assert coding_set2.reverse_string("") == ""


def test_fibonacci_ten_terms():
    assert coding_set2.fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_fibonacci_zero_terms():
    assert coding_set2.fibonacci(0) == []


def test_fibonacci_rejects_negative():
    with pytest.raises(ValueError):
        coding_set2.fibonacci(-1)


@pytest.mark.parametrize("text", ["madam", "a", "", "abba"])
def test_is_palindrome_true(text):
    assert coding_set2.is_palindrome(text)


@pytest.mark.parametrize("text", ["hello", "Madam", "ab"])
def test_is_palindrome_false(text):
    assert not coding_set2.is_palindrome(text)


@pytest.mark.parametrize(
    "text, expected", [("education", 5), ("EDUCATION", 5), ("rhythm", 0), ("", 0)]
)
def test_count_vowels(text, expected):
    assert coding_set2.count_vowels(text) == expected


def test_remove_duplicates_keeps_first_occurrences():
    assert coding_set2.remove_duplicates([1, 2, 2, 3, 4, 4, 5]) == [1, 2, 3, 4, 5]


def test_remove_duplicates_does_not_mutate_input():
    numbers = [1, 1, 2]
    coding_set2.remove_duplicates(numbers)
    assert numbers == [1, 1, 2]


def test_dictionary_keys():
    assert coding_set2.dictionary_keys({"a": 1, "b": 2, "c": 3}) == ["a", "b", "c"]


def test_divisible_by_three():
    numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
    assert coding_set2.divisible_by_three(numbers) == (3, 6, 9, 12)


@pytest.mark.parametrize("year", [2000, 2024, 1996, 400])
def test_is_leap_year_true(year):
    assert coding_set2.is_leap_year(year)


@pytest.mark.parametrize("year", [1900, 2100, 2023, 1])
def test_is_leap_year_false(year):
    assert not coding_set2.is_leap_year(year)


@pytest.mark.parametrize(
    "amount, expected",
    [
        (250, "Positive (Deposit)"),
        (-250, "Negative (Withdrawal)"),
        (0, "Zero (No Transaction)"),
    ],
)
def test_classify_transaction(amount, expected):
    assert coding_set2.classify_transaction(amount) == expected


def test_sum_of_digits():
    assert coding_set2.sum_of_digits(1234) == 10
    assert coding_set2.sum_of_digits(0) == 0


def test_sum_of_digits_rejects_negative():
    with pytest.raises(ValueError):
        coding_set2.sum_of_digits(-12)


def test_reverse_number():
    assert coding_set2.reverse_number(12345) == 54321
    assert coding_set2.reverse_number(100) == 1


def test_reverse_number_rejects_negative():
    with pytest.raises(ValueError):
        coding_set2.reverse_number(-5)


@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (6, 720)])
def test_factorial_recursive(n, expected):
    assert coding_set2.factorial_recursive(n) == expected


def test_factorial_recursive_rejects_negative():
    with pytest.raises(ValueError):
        coding_set2.factorial_recursive(-3)


@pytest.mark.parametrize("number", [0, 1, 9, 153, 370, 9474])
def test_is_armstrong_true(number):
    assert coding_set2.is_armstrong(number)


@pytest.mark.parametrize("number", [10, 100, 154, 9475])
def test_is_armstrong_false(number):
    assert not coding_set2.is_armstrong(number)


def test_swap_first_last():
    assert coding_set2.swap_first_last("python") == "nythop"


@pytest.mark.parametrize("text", ["", "a"])
def test_swap_first_last_short_text_unchanged(text):
    assert coding_set2.swap_first_last(text) == text


@pytest.mark.parametrize(
    "number, expected", [(0, "0"), (1, "1"), (2, "10"), (10, "1010"), (255, "11111111")]
)
def test_decimal_to_binary(number, expected):
    assert coding_set2.decimal_to_binary(number) == expected


def test_decimal_to_binary_rejects_negative():
    with pytest.raises(ValueError):
        coding_set2.decimal_to_binary(-4)


def test_longest_word():
    assert coding_set2.longest_word("the quick brown elephant jumps") == "elephant"


def test_longest_word_returns_first_of_equal_lengths():
    assert coding_set2.longest_word("cat bat") == "cat"


def test_longest_word_empty_sentence():
    assert coding_set2.longest_word("   ") == ""


def test_are_anagrams_ignores_case_and_spaces():
    assert coding_set2.are_anagrams("Listen", "Silent")
    assert coding_set2.are_anagrams("dormitory", "dirty room")


def test_are_anagrams_false():
    assert not coding_set2.are_anagrams("hello", "world")
