import pytest

from pysets import debug_set1


def test_count_up_to():
    assert debug_set1.count_up_to(5) == [0, 1, 2, 3, 4]


def test_count_up_to_zero():
    assert debug_set1.count_up_to(0) == []


def test_add_int_and_numeric_string():
    assert debug_set1.add_int_and_numeric_string(10, "5") == 15


def test_add_int_and_numeric_string_rejects_non_numeric():
    with pytest.raises(ValueError):
        debug_set1.add_int_and_numeric_string(10, "five")


def test_add_numbers():
    assert debug_set1.add_numbers(5, 5) == 10
    assert debug_set1.add_numbers(-2, 2) == 0


def test_element_at():
    assert debug_set1.element_at([1, 2, 3, 4], 3) == 4


def test_element_at_out_of_range():
    with pytest.raises(IndexError):
        debug_set1.element_at([1, 2, 3], 3)


def test_divide():
    assert debug_set1.divide(5, 5) == 1


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        debug_set1.divide(5, 0)


def test_format_name_and_age():
    assert debug_set1.format_name_and_age("Alice", 25) == "Name: Alice\nAge: 25"


def test_describe_x():
    assert debug_set1.describe_x(5) == "x is 5"
    assert debug_set1.describe_x(10) == "x is 10"


def test_greet():
    assert debug_set1.greet("Alice") == "Hello, Alice"


@pytest.mark.parametrize(
    "number, expected",
    [(3, "Number is Positive"), (-3, "Number is Negative"), (0, "Number is Negative")],
)
def test_classify_number(number, expected):
    assert debug_set1.classify_number(number) == expected
