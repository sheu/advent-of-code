import unittest

from solution import first_blocking_count, parse_input, part1, part2, shortest_path


EXAMPLE = """\
5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0
"""


class SolutionTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(part1(EXAMPLE, size=7, fallen=12), 22)

    def test_part2_official_example_and_blocking_boundary(self):
        self.assertEqual(part2(EXAMPLE, size=7), "6,1")
        positions = parse_input(EXAMPLE, size=7)
        count = first_blocking_count(positions, size=7)
        self.assertEqual(count, 21)
        self.assertIsNotNone(shortest_path(7, set(positions[:count - 1])))
        self.assertIsNone(shortest_path(7, set(positions[:count])))

    def test_part2_first_byte_can_block_an_endpoint(self):
        for text, size, expected in (
            ("0,0\n1,1", 3, "0,0"),
            ("2,2\n1,1", 3, "2,2"),
            ("0,0", 1, "0,0"),
        ):
            with self.subTest(size=size, text=text):
                self.assertEqual(part2(text, size=size), expected)

    def test_part2_last_byte_blocks_after_duplicate_coordinates(self):
        text = "1,0\n1,0\n1,1\n1,2"
        self.assertEqual(part2(text, size=3), "1,2")
        self.assertEqual(first_blocking_count(parse_input(text, 3), 3), 4)

    def test_part2_reports_when_no_byte_blocks_the_exit(self):
        with self.assertRaisesRegex(ValueError, "remains reachable"):
            part2("1,1", size=3)

    def test_zero_fallen_bytes_and_single_cell_grid(self):
        self.assertEqual(part1("1,1", size=3, fallen=0), 4)
        self.assertEqual(part1("0,0", size=1, fallen=0), 0)

    def test_byte_count_preserves_order_and_duplicate_coordinates(self):
        text = "1,0\n1,0\n1,1\n1,2"
        self.assertEqual(part1(text, size=3, fallen=3), 4)
        with self.assertRaisesRegex(ValueError, "unreachable"):
            part1(text, size=3, fallen=4)

    def test_blocked_start_or_exit_is_unreachable(self):
        for text in ("0,0", "2,2"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "unreachable"):
                part1(text, size=3, fallen=1)

    def test_rejects_invalid_coordinates(self):
        for text in ("", "1", "1,x", "-1,0", "7,0"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text, size=7)

    def test_rejects_invalid_size_or_byte_count(self):
        for size, fallen in ((0, 0), (-1, 0), (3, -1), (3, 2)):
            with self.subTest(size=size, fallen=fallen), self.assertRaises(ValueError):
                part1("1,1", size=size, fallen=fallen)


if __name__ == "__main__":
    unittest.main()
