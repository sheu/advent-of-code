import unittest

from solution import Warehouse, parse_input, part1, part2, simulate


SMALL_EXAMPLE = """\
########
#..O.O.#
##@.O..#
#...O..#
#.#.O..#
#...O..#
#......#
########

<^^>>>vv<v>>v<<
"""

LARGE_EXAMPLE = """\
##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^
"""

WIDE_EXAMPLE = """\
#######
#...#.#
#.....#
#..OO@#
#..O..#
#.....#
#######

<vv<<^^<<^^
"""


class SolutionTests(unittest.TestCase):
    def test_part1_small_example(self):
        self.assertEqual(part1(SMALL_EXAMPLE), 2028)

    def test_part1_large_example(self):
        self.assertEqual(part1(LARGE_EXAMPLE), 10092)

    def test_part2_large_example(self):
        self.assertEqual(part2(LARGE_EXAMPLE), 9021)

    def test_render_part1_matches_official_final_map(self):
        expected = """\
##########
#.O.O.OOO#
#........#
#OO......#
#OO@.....#
#O#.....O#
#O.....OO#
#O.....OO#
#OO....OO#
##########"""
        self.assertEqual(simulate(LARGE_EXAMPLE).render(), expected)

    def test_render_part2_matches_official_final_map(self):
        expected = """\
####################
##[].......[].[][]##
##[]...........[].##
##[]........[][][]##
##[]......[]....[]##
##..##......[]....##
##..[]............##
##..@......[].[][]##
##......[][]..[]..##
####################"""
        self.assertEqual(simulate(LARGE_EXAMPLE, wide=True).render(), expected)

    def test_part2_small_example_final_positions(self):
        warehouse, moves = parse_input(WIDE_EXAMPLE, wide=True)
        warehouse.run(moves)
        self.assertEqual(warehouse.robot, (5, 2))
        self.assertEqual(warehouse.boxes, {(5, 1), (7, 2), (6, 3)})
        self.assertEqual(warehouse.gps_sum(), 618)

    def test_pushes_a_chain_of_boxes(self):
        warehouse, moves = parse_input("#######\n#@OO..#\n#######\n\n>>")
        warehouse.run(moves)
        self.assertEqual(warehouse.robot, (3, 1))
        self.assertEqual(warehouse.boxes, {(4, 1), (5, 1)})

    def test_blocked_chain_changes_nothing(self):
        warehouse, moves = parse_input("#######\n#@OO#.#\n#######\n\n>")
        before = warehouse.robot, warehouse.boxes.copy()
        warehouse.run(moves)
        self.assertEqual((warehouse.robot, warehouse.boxes), before)

    def test_wide_horizontal_push_from_either_half(self):
        cases = (
            ("#@OO...#", ">>>>", (6, 1), {(7, 1), (9, 1)}),
            ("#...OO@#", "<<", (10, 1), {(6, 1), (8, 1)}),
        )
        for row, moves, robot, boxes in cases:
            with self.subTest(moves=moves):
                warehouse, _ = parse_input(f"########\n{row}\n########\n\n", wide=True)
                warehouse.run(moves)
                self.assertEqual(warehouse.robot, robot)
                self.assertEqual(warehouse.boxes, boxes)

    def test_vertical_push_collects_branches_and_shared_dependencies(self):
        walls = {(x, y) for x in range(10) for y in range(7)
                 if x in (0, 9) or y in (0, 6)}
        for direction in ("^", "v"):
            with self.subTest(direction=direction):
                def reflect(position):
                    x, y = position
                    return x, y if direction == "^" else 6 - y

                warehouse = Warehouse(
                    10, 7, walls,
                    {reflect(position) for position in ((4, 4), (3, 3), (5, 3), (4, 2))},
                    reflect((4, 5)), box_width=2,
                )
                warehouse.move(direction)
                self.assertEqual(warehouse.robot, reflect((4, 4)))
                self.assertEqual(
                    warehouse.boxes,
                    {reflect(position) for position in ((4, 3), (3, 2), (5, 2), (4, 1))},
                )

    def test_wall_in_one_branch_blocks_entire_wide_push(self):
        walls = {(x, y) for x in range(10) for y in range(7)
                 if x in (0, 9) or y in (0, 6)}
        walls.add((6, 2))
        warehouse = Warehouse(
            10, 7, walls, {(4, 4), (3, 3), (5, 3), (4, 2)}, (4, 5), box_width=2
        )
        before = warehouse.robot, warehouse.boxes.copy()
        warehouse.move("^")
        self.assertEqual((warehouse.robot, warehouse.boxes), before)

    def test_rejects_invalid_input(self):
        invalid = (
            "",
            "###\n#@#\n###",
            "###\n#@#\n##\n\n",
            "###\n#@X\n###\n\n",
            "###\n#@.\n###\n\n",
            "####\n#@@#\n####\n\n",
            "###\n#.#\n###\n\n",
            "###\n#@#\n###\n\nx",
        )
        for text in invalid:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
