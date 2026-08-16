import unittest

import set_utils


class SetUtilsTest(unittest.TestCase):
    def test_reverse_text(self):
        self.assertEqual(set_utils.reverse_text("hello"), "olleh")

    def test_reverse_number(self):
        self.assertEqual(set_utils.reverse_number(1234), 4321)
        self.assertEqual(set_utils.reverse_number(-120), -21)

    def test_is_palindrome(self):
        self.assertTrue(set_utils.is_palindrome("madam"))
        self.assertFalse(set_utils.is_palindrome("hello"))

    def test_factorial(self):
        self.assertEqual(set_utils.factorial(0), 1)
        self.assertEqual(set_utils.factorial(5), 120)
        with self.assertRaises(ValueError):
            set_utils.factorial(-1)

    def test_is_prime(self):
        primes = [2, 3, 5, 7, 11, 13, 97]
        for value in primes:
            self.assertTrue(set_utils.is_prime(value), value)
        for value in [-5, 0, 1, 4, 9, 15, 100]:
            self.assertFalse(set_utils.is_prime(value), value)

    def test_digit_sum(self):
        self.assertEqual(set_utils.digit_sum(1234), 10)
        self.assertEqual(set_utils.digit_sum(-45), 9)

    def test_is_armstrong(self):
        self.assertTrue(set_utils.is_armstrong(153))
        self.assertTrue(set_utils.is_armstrong(9474))
        self.assertFalse(set_utils.is_armstrong(154))

    def test_is_leap_year(self):
        self.assertTrue(set_utils.is_leap_year(2000))
        self.assertTrue(set_utils.is_leap_year(2024))
        self.assertFalse(set_utils.is_leap_year(1900))
        self.assertFalse(set_utils.is_leap_year(2023))

    def test_count_vowels(self):
        self.assertEqual(set_utils.count_vowels("education"), 5)
        self.assertEqual(set_utils.count_vowels("rhythm"), 0)

    def test_remove_duplicates(self):
        self.assertEqual(set_utils.remove_duplicates([1, 2, 2, 3, 4, 4, 5]), [1, 2, 3, 4, 5])

    def test_fibonacci(self):
        self.assertEqual(set_utils.fibonacci(0), [])
        self.assertEqual(set_utils.fibonacci(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])

    def test_longest_word(self):
        self.assertEqual(set_utils.longest_word("a python developer writes tests"), "developer")
        self.assertEqual(set_utils.longest_word(""), "")

    def test_are_anagrams(self):
        self.assertTrue(set_utils.are_anagrams("Listen", "Silent"))
        self.assertTrue(set_utils.are_anagrams("dormitory", "dirty room"))
        self.assertFalse(set_utils.are_anagrams("hello", "world"))

    def test_to_binary(self):
        self.assertEqual(set_utils.to_binary(0), "0")
        self.assertEqual(set_utils.to_binary(10), "1010")
        with self.assertRaises(ValueError):
            set_utils.to_binary(-1)

    def test_swap_first_last(self):
        self.assertEqual(set_utils.swap_first_last("python"), "nythop")
        self.assertEqual(set_utils.swap_first_last("a"), "a")

    def test_sign_label(self):
        labels = ("Positive (Deposit)", "Negative (Withdrawal)", "Zero (No Transaction)")
        self.assertEqual(set_utils.sign_label(10, labels), "Positive (Deposit)")
        self.assertEqual(set_utils.sign_label(-10, labels), "Negative (Withdrawal)")
        self.assertEqual(set_utils.sign_label(0, labels), "Zero (No Transaction)")

    def test_number_helpers(self):
        self.assertEqual(list(set_utils.numbers(1, 5)), [1, 2, 3, 4, 5])
        self.assertEqual(set_utils.even_numbers(5), [2, 4, 6, 8, 10])
        self.assertEqual(set_utils.join_numbers([1, 2, 3]), "1 2 3")

    def test_describe_types(self):
        self.assertEqual(
            set_utils.describe_types({"v": 42, "a": "Kavya"}),
            ["v = 42 (int)", "a = Kavya (str)"],
        )


if __name__ == "__main__":
    unittest.main()
