import pytest

from pysets import debug_set2


def test_square_root():
    assert debug_set2.square_root(16) == 4.0


def test_square_root_rejects_negative():
    with pytest.raises(ValueError):
        debug_set2.square_root(-1)


def test_add_five():
    assert debug_set2.add_five(10) == 15


def test_describe_if_ten():
    assert debug_set2.describe_if_ten(10) == "x is 10"
    assert debug_set2.describe_if_ten(5) is None


def test_sorted_numbers():
    assert debug_set2.sorted_numbers([5, 3, 8, 2]) == [2, 3, 5, 8]


def test_sorted_numbers_does_not_mutate_input():
    numbers = [5, 3, 8, 2]
    debug_set2.sorted_numbers(numbers)
    assert numbers == [5, 3, 8, 2]


def test_square():
    assert debug_set2.square(4) == 16
    assert debug_set2.square(-3) == 9


def test_replace_in_tuple():
    assert debug_set2.replace_in_tuple((1, 2, 3), 1, 5) == (1, 5, 3)


def test_replace_in_tuple_out_of_range():
    with pytest.raises(IndexError):
        debug_set2.replace_in_tuple((1, 2, 3), 5, 0)


def test_introduce():
    assert debug_set2.introduce("Alice", 25) == "My name is Alice and I am 25 years old"


def test_lists_are_equal_compares_by_value():
    first = [1, 2, 3]
    second = [1, 2, 3]
    assert first is not second
    assert debug_set2.lists_are_equal(first, second)


def test_lists_are_equal_false():
    assert not debug_set2.lists_are_equal([1, 2, 3], [3, 2, 1])


def test_count_down_from():
    assert debug_set2.count_down_from(5, 1) == [5, 4, 3, 2]


def test_count_down_from_empty_when_start_below_stop():
    assert debug_set2.count_down_from(1, 5) == []


def test_student_field():
    student = {"name": "John", "age": 20}
    assert debug_set2.student_field(student, "name") == "John"
    assert debug_set2.student_field(student, "age") == 20


def test_student_field_missing_key():
    with pytest.raises(KeyError):
        debug_set2.student_field({"name": "John"}, "age")


def test_floor_divide():
    assert debug_set2.floor_divide(10, 3) == 3
