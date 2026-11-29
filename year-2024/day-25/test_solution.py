import unittest

from solution import parse_input, part1


EXAMPLE = """\
#####
.####
.####
.####
.#.#.
.#...
.....

#####
##.##
.#.##
...##
...#.
...#.
.....

.....
#....
#....
#...#
#.#.#
#.###
#####

.....
.....
#.#..
###..
###.#
###.#
#####

.....
.....
.....
#....
#.#..
#.#.#
#####
"""


def schematic(heights, lock):
    return "\n".join("".join(
        "#" if (y <= height if lock else y >= 6 - height) else "."
        for height in heights
    ) for y in range(7))


class SolutionTests(unittest.TestCase):
    def test_official_example(self):
        self.assertEqual(part1(EXAMPLE), 3)

    def test_exact_fit_and_overlap(self):
        lock = schematic((2, 2, 2, 2, 2), True)
        self.assertEqual(part1(lock + "\n\n" + schematic((3, 3, 3, 3, 3), False)), 1)
        self.assertEqual(part1(lock + "\n\n" + schematic((4, 3, 3, 3, 3), False)), 0)

    def test_identical_schematics_are_distinct_physical_locks(self):
        lock = schematic((0, 0, 0, 0, 0), True)
        key = schematic((0, 0, 0, 0, 0), False)
        self.assertEqual(part1(lock + "\n\n" + lock + "\n\n" + key), 2)

    def test_invalid_shape_and_holes(self):
        for text in ("", "#####", "#####\n.....\n#....\n.....\n.....\n.....\n....."):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
