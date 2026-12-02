import unittest

from solution import steps_for_string2


class StepsForString2Tests(unittest.TestCase):
    def test_selects_largest_step_and_updates_current_character(self):
        self.assertEqual(steps_for_string2("oyb"), [4, 4, 5])

    def test_removes_only_one_occurrence_at_a_time(self):
        self.assertEqual(steps_for_string2("yy"), [2, 6])

    def test_same_character_takes_a_full_lap(self):
        self.assertEqual(steps_for_string2("ry"), [6, 2])

    def test_empty_string(self):
        self.assertEqual(steps_for_string2(""), [])


if __name__ == "__main__":
    unittest.main()
