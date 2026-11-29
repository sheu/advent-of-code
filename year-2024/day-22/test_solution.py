import unittest
from unittest.mock import patch

from solution import buyer_prices, final_secret, next_secret, parse_input, part1, part2


class SolutionTests(unittest.TestCase):
    def test_official_secret_sequence(self):
        secret = 123
        actual = []
        for _ in range(10):
            secret = next_secret(secret)
            actual.append(secret)
        self.assertEqual(actual, [15887950, 16495136, 527345, 704524, 1553684,
                                  12683156, 11100544, 12249484, 7753432, 5908254])

    def test_official_part1_example(self):
        self.assertEqual(part1("1\n10\n100\n2024\n"), 37327623)

    def test_zero_and_zero_steps(self):
        self.assertEqual(final_secret(0), 0)
        self.assertEqual(final_secret(123, steps=0), 123)

    def test_official_part2_example(self):
        self.assertEqual(part2("1\n2\n3\n2024\n"), 23)
        self.assertEqual(buyer_prices(123, steps=10)[(-1, -1, 0, 2)], 6)

    def test_first_sale_is_kept_even_if_zero(self):
        with patch("solution.next_secret", side_effect=[0, 0, 0, 0, 9, 9, 9, 9, 9]):
            self.assertEqual(buyer_prices(0, steps=9)[(0, 0, 0, 0)], 0)

    def test_identical_secrets_still_represent_distinct_buyers(self):
        self.assertEqual(part2("1\n1\n"), 2 * part2("1\n"))

    def test_invalid_input(self):
        for text in ("", "-1", "1\n\n2", "x"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
