import unittest

from solution import code_length, parse_input, part1, part2


EXAMPLE = "029A\n980A\n179A\n456A\n379A\n"


class SolutionTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(part1(EXAMPLE), 126384)
        self.assertEqual([code_length(code) for code in parse_input(EXAMPLE)], [68, 60, 68, 64, 64])

    def test_direct_numeric_control(self):
        self.assertEqual(code_length("029A", robots=0), 12)

    def test_twenty_five_robot_example(self):
        self.assertEqual(part2(EXAMPLE), 154115708116294)

    def test_invalid_codes_and_depth(self):
        for text in ("", "029", "A", "02XA", "029A\n\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)
        with self.assertRaises(ValueError):
            code_length("029A", robots=-1)


if __name__ == "__main__":
    unittest.main()
