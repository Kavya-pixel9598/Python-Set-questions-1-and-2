import pytest

from pysets import coding_set1


def test_numbers_up_to_matches_expected_output():
    assert coding_set1.numbers_up_to(5) == [1, 2, 3, 4, 5]


def test_numbers_up_to_zero_is_empty():
    assert coding_set1.numbers_up_to(0) == []


def test_first_even_numbers_matches_expected_output():
    assert coding_set1.first_even_numbers(5) == [2, 4, 6, 8, 10]


def test_first_even_numbers_zero_is_empty():
    assert coding_set1.first_even_numbers(0) == []


def test_sum_up_to_ten():
    assert coding_set1.sum_up_to(10) == 55


@pytest.mark.parametrize(
    "n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)]
)
def test_factorial(n, expected):
    assert coding_set1.factorial(n) == expected


def test_factorial_rejects_negative():
    with pytest.raises(ValueError):
        coding_set1.factorial(-1)


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
def test_is_prime_true_for_primes(n):
    assert coding_set1.is_prime(n)


@pytest.mark.parametrize("n", [-5, 0, 1, 4, 9, 15, 25, 100])
def test_is_prime_false_for_non_primes(n):
    assert not coding_set1.is_prime(n)


def test_describe_prime_wording():
    assert coding_set1.describe_prime(7) == "7 is a prime number"
    assert coding_set1.describe_prime(8) == "8 is not a prime number"
