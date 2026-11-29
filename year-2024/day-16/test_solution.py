import unittest

from solution import best_paths, parse_maze, part1, part2


EXAMPLE_ONE = """\
###############
#.......#....E#
#.#.###.#.###.#
#.....#.#...#.#
#.###.#####.#.#
#.#.#.......#.#
#.#.#####.###.#
#...........#.#
###.#.#####.#.#
#...#.....#.#.#
#.#.#.###.#.#.#
#.....#...#.#.#
#.###.#.#.#.#.#
#S..#.....#...#
###############
"""

EXAMPLE_TWO = """\
#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################
"""


class SolutionTests(unittest.TestCase):
    def test_first_official_example(self):
        self.assertEqual(part1(EXAMPLE_ONE), 7036)

    def test_second_official_example(self):
        self.assertEqual(part1(EXAMPLE_TWO), 11048)

    def test_part2_first_official_example(self):
        self.assertEqual(part2(EXAMPLE_ONE), 45)

    def test_part2_second_official_example(self):
        self.assertEqual(part2(EXAMPLE_TWO), 64)

    def test_starts_facing_east(self):
        self.assertEqual(part1("#####\n#S.E#\n#####"), 2)

    def test_can_turn_around_in_a_dead_end(self):
        self.assertEqual(part1("#####\n#E.S#\n#####"), 2002)

    def test_counts_endpoints_once_despite_turns(self):
        for text in ("#####\n#S.E#\n#####", "#####\n#E.S#\n#####"):
            with self.subTest(text=text):
                self.assertEqual(part2(text), 3)

    def test_includes_tied_paths_with_different_end_facings(self):
        maze = parse_maze("#######\n#.....#\n#S#..E#\n#.....#\n#######")
        score, tiles = best_paths(maze)
        expected = (
            {(1, 2), (5, 2)}
            | {(x, 1) for x in range(1, 6)}
            | {(x, 3) for x in range(1, 6)}
        )
        self.assertEqual(score, 3006)
        self.assertEqual(tiles, expected)

    def test_includes_all_equal_cost_predecessors_after_paths_merge(self):
        maze = parse_maze("#########\n#.....###\n#S#....E#\n#.....###\n#########")
        score, tiles = best_paths(maze)
        expected = (
            {(1, 2)}
            | {(x, 2) for x in range(3, 8)}
            | {(x, y) for x in range(1, 6) for y in (1, 3)}
        )
        self.assertEqual(score, 4008)
        self.assertEqual(tiles, expected)

    def test_unreachable_end_is_an_error(self):
        for solve in (part1, part2):
            with self.subTest(part=solve.__name__), self.assertRaisesRegex(
                ValueError, "unreachable"
            ):
                solve("#####\n#S#E#\n#####")

    def test_rejects_invalid_maze(self):
        for text in ("", "SE\n#", "S?E", "S..", "..E", "SSE", "SEE"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_maze(text)


if __name__ == "__main__":
    unittest.main()
