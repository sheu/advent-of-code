import unittest

from solution import count_cheats, distance_map, parse_input, part1, part2


EXAMPLE = """\
###############
#...#...#.....#
#.#.#.#.#.###.#
#S#...#.#.#...#
#######.#.#.###
#######.#.#...#
#######.#.###.#
###..E#...#...#
###.#######.###
#...###...#...#
#.#####.#.###.#
#.#...#.#.#...#
#.#.#.#.#.#.###
#...#...#...###
###############
"""


class SolutionTests(unittest.TestCase):
    def test_official_normal_race_time(self):
        track = parse_input(EXAMPLE)
        self.assertEqual(distance_map(track, track.start)[track.end], 84)

    def test_official_example_cheat_counts(self):
        for saving, expected in ((2, 44), (12, 8), (20, 5), (40, 2), (64, 1), (100, 0)):
            with self.subTest(saving=saving):
                self.assertEqual(part1(EXAMPLE, min_saving=saving), expected)

    def test_part2_official_example_cheat_counts(self):
        for saving, expected in ((50, 285), (72, 29), (74, 7), (76, 3), (77, 0), (100, 0)):
            with self.subTest(saving=saving):
                self.assertEqual(part2(EXAMPLE, min_saving=saving), expected)

    def test_part2_includes_shorter_cheats_without_counting_routes_twice(self):
        text = "######\n##...#\n##S#.#\n###E.#\n######"
        self.assertEqual(part2(text, min_saving=4), 1)

    def test_part2_duration_includes_twenty_but_excludes_twenty_one(self):
        for end_y in (19, 20):
            with self.subTest(end_y=end_y):
                rows = (
                    ["#####", "#S###"]
                    + ["#.###"] * (end_y - 2)
                    + ["#.#E#", "#.#.#", "#...#", "#####"]
                )
                self.assertEqual(part2("\n".join(rows), min_saving=4), 19)

    def test_diagonal_cheat_is_counted_once_by_endpoints(self):
        text = "######\n##...#\n##S#.#\n###E.#\n######"
        self.assertEqual(part1(text, min_saving=4), 1)

    def test_straight_track_has_no_time_saving_cheats(self):
        self.assertEqual(part1("#######\n#S...E#\n#######", min_saving=1), 0)

    def test_unreachable_normal_route_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "unreachable"):
            part1("#####\n#S#E#\n#####")

    def test_rejects_invalid_track(self):
        for text in ("", "SE\n#", "S?E", "S..", "..E", "SSE", "SEE"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)

    def test_rejects_invalid_cheat_limits(self):
        track = parse_input("#####\n#S.E#\n#####")
        for duration, saving in ((0, 1), (-1, 1), (2, 0), (2, -1)):
            with self.subTest(duration=duration, saving=saving), self.assertRaises(ValueError):
                count_cheats(track, duration=duration, min_saving=saving)


if __name__ == "__main__":
    unittest.main()
