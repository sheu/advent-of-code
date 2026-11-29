import unittest

from solution import Robot, parse_robots, positions_at, render, safety_factor, tree_time


EXAMPLE = """\
p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3
"""


class SolutionTests(unittest.TestCase):
    def test_example_safety_factor(self):
        self.assertEqual(safety_factor(parse_robots(EXAMPLE), 11, 7), 12)

    def test_motion_wraps_in_both_directions(self):
        self.assertEqual(positions_at([Robot(2, 4, 2, -3)], 5, 11, 7), [(1, 3)])
        self.assertEqual(positions_at([Robot(0, 0, -1, 1)], 8, 11, 7), [(3, 1)])

    def test_counts_overlapping_robots_and_excludes_middle_axes(self):
        robots = [
            Robot(0, 0, 0, 0),
            Robot(0, 0, 0, 0),
            Robot(4, 0, 0, 0),
            Robot(0, 4, 0, 0),
            Robot(4, 4, 0, 0),
            Robot(2, 0, 0, 0),
            Robot(0, 2, 0, 0),
            Robot(2, 2, 0, 0),
        ]
        self.assertEqual(safety_factor(robots, 5, 5), 2)

    def test_empty_quadrant_gives_zero(self):
        self.assertEqual(safety_factor([Robot(0, 0, 0, 0)], 5, 5), 0)

    def test_tree_search_checks_entire_period(self):
        robots = [Robot(0, 0, 0, 0), Robot(2, 1, 1, 1)]
        # First neighboring frame is t=28, near the end of the 35-second cycle.
        self.assertEqual(tree_time(robots, 5, 7), 28)

    def test_tree_search_returns_earliest_tied_frame(self):
        robots = [Robot(1, 1, 0, 0), Robot(2, 1, 0, 0)]
        self.assertEqual(tree_time(robots, 5, 7), 0)

    def test_render_uses_wrapped_positions(self):
        robots = [Robot(0, 0, -1, -1), Robot(0, 0, -1, -1)]
        self.assertEqual(render(robots, 1, 3, 3), "...\n...\n..#")

    def test_rejects_invalid_and_empty_input(self):
        for text in ("", "\n", "p=1,2", "p=1,2 v=3,4 garbage"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_robots(text)


if __name__ == "__main__":
    unittest.main()
