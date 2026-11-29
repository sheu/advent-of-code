import unittest

from solution import Computer, find_quine, parse_input, part1, part2


EXAMPLE = """\
Register A: 729
Register B: 0
Register C: 0

Program: 0,1,5,4,3,0
"""

QUINE_EXAMPLE = """\
Register A: 2024
Register B: 0
Register C: 0

Program: 0,3,5,4,3,0
"""


class SolutionTests(unittest.TestCase):
    def test_official_example_output(self):
        self.assertEqual(part1(EXAMPLE), "4,6,3,5,6,3,5,2,1,0")

    def test_part2_official_example_finds_lowest_a(self):
        answer = part2(QUINE_EXAMPLE)
        self.assertEqual(answer, 117440)
        computer = parse_input(QUINE_EXAMPLE)
        computer.a = answer
        self.assertEqual(computer.run(), computer.program)

    def test_part2_ignores_original_a_without_mutating_input(self):
        computer = parse_input(QUINE_EXAMPLE)
        computer.a = 1
        self.assertEqual(find_quine(computer), 117440)
        self.assertEqual((computer.a, computer.b, computer.c), (1, 0, 0))
        self.assertEqual(computer.pointer, 0)
        self.assertEqual(computer.output, [])

    def test_part2_reports_no_solution(self):
        with self.assertRaisesRegex(ValueError, "No register A"):
            find_quine(Computer(0, 0, 0, (0, 3, 5, 0, 3, 0)))

    def test_part2_rejects_programs_without_reverse_search_invariants(self):
        programs = (
            (0, 1, 5, 4, 3, 0),
            (0, 3, 5, 5, 3, 0),
            (1, 1, 0, 3, 5, 5, 3, 0),
            (0, 3, 5, 4, 5, 4, 3, 0),
            (0, 3, 5, 4, 3, 2),
            (0, 3, 5, 4, 3, 0, 2),
        )
        for program in programs:
            with self.subTest(program=program), self.assertRaisesRegex(ValueError, "Part 2"):
                find_quine(Computer(0, 0, 0, program))

    def test_official_instruction_examples(self):
        cases = (
            (Computer(0, 0, 9, (2, 6)), (), (0, 1, 9)),
            (Computer(10, 0, 0, (5, 0, 5, 1, 5, 4)), (0, 1, 2), (10, 0, 0)),
            (
                Computer(2024, 0, 0, (0, 1, 5, 4, 3, 0)),
                (4, 2, 5, 6, 7, 7, 7, 7, 3, 1, 0),
                (0, 0, 0),
            ),
            (Computer(0, 29, 0, (1, 7)), (), (0, 26, 0)),
            (Computer(0, 2024, 43690, (4, 0)), (), (0, 44354, 43690)),
            (Computer(0, 2024, 43690, (4, 7)), (), (0, 44354, 43690)),
        )
        for computer, output, registers in cases:
            with self.subTest(program=computer.program):
                self.assertEqual(computer.run(), output)
                self.assertEqual((computer.a, computer.b, computer.c), registers)

    def test_division_uses_a_and_truncates_toward_zero(self):
        cases = (
            (Computer(64, 3, 2, (6, 5, 7, 6)), (64, 8, 16)),
            (Computer(-9, 0, 0, (0, 1)), (-4, 0, 0)),
            (Computer(-3, -1, 0, (6, 5)), (-3, -6, 0)),
        )
        for computer, registers in cases:
            with self.subTest(program=computer.program, a=computer.a):
                computer.run()
                self.assertEqual((computer.a, computer.b, computer.c), registers)

    def test_jump_uses_absolute_program_index_not_instruction_number(self):
        computer = Computer(1, 0, 0, (3, 3, 0, 5, 2, 3, 6, 0))
        self.assertEqual(computer.run(), (2,))
        self.assertEqual(computer.b, 1)

    def test_reserved_combo_operand_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "reserved combo"):
            Computer(0, 0, 0, (5, 7)).run()

    def test_missing_operand_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Missing operand"):
            Computer(0, 0, 0, (5,)).run()

    def test_nonhalting_cycle_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "cycle"):
            Computer(1, 0, 0, (3, 0)).run()

    def test_rejects_invalid_input(self):
        invalid = (
            "",
            EXAMPLE.replace("Register C: 0\n", ""),
            EXAMPLE.replace("729", "invalid"),
            EXAMPLE.replace("Program: 0", "Program: 8"),
            EXAMPLE.replace("0,1,5,4,3,0", "0,1,"),
        )
        for text in invalid:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)


if __name__ == "__main__":
    unittest.main()
