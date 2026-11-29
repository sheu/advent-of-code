import unittest

from solution import can_make, count_arrangements, parse_input, part1, part2


EXAMPLE = """\
r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb
"""


class SolutionTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(part1(EXAMPLE), 6)

    def test_part2_official_example(self):
        self.assertEqual(part2(EXAMPLE), 16)
        patterns, designs = parse_input(EXAMPLE)
        self.assertEqual(
            [count_arrangements(design, patterns) for design in designs],
            [2, 1, 4, 6, 0, 1, 2, 0],
        )

    def test_counts_all_overlapping_pattern_choices(self):
        self.assertEqual(count_arrangements("rrrr", ("r", "rr")), 5)

    def test_empty_and_impossible_design_counts(self):
        self.assertEqual(count_arrangements("", ("r",)), 1)
        self.assertEqual(count_arrangements("u", ("r",)), 0)

    def test_duplicate_pattern_entries_do_not_multiply_arrangements(self):
        self.assertEqual(part2("r, r, rr\n\nrr"), 2)

    def test_does_not_greedily_choose_the_longest_pattern(self):
        self.assertTrue(can_make("wrr", ("wr", "w", "rr")))

    def test_patterns_can_be_reused_but_not_reversed(self):
        self.assertTrue(can_make("rrrr", ("r",)))
        self.assertFalse(can_make("rw", ("wr",)))

    def test_requires_the_entire_design_to_match(self):
        self.assertFalse(can_make("wru", ("wr", "r")))

    def test_long_design_does_not_require_recursion(self):
        self.assertTrue(can_make("r" * 5000, ("r",)))

    def test_rejects_invalid_input(self):
        invalid = (
            "",
            "r\nrr",
            "r,\n\nrr",
            "r, x\n\nrr",
            "r\n\nrx",
            "r\n\n",
            "r\n\nrr\n\nr",
        )
        for text in invalid:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
