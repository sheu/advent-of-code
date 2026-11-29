import time
import tkinter as tk
import unittest

from solution import parse_input, simulate
from visualize import WarehouseViewer


EXAMPLE = "########\n#@OO...#\n########\n\n>>>>"


class ViewerTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.viewer = WarehouseViewer(self.root, EXAMPLE)

    def tearDown(self):
        self.viewer.close()

    def test_step_updates_simulation_and_canvas(self):
        expected, moves = parse_input(EXAMPLE)
        expected.move(moves[0])
        self.viewer.step()
        self.assertEqual(self.viewer.warehouse.render(), expected.render())
        self.assertEqual(self.viewer.move_index, 1)
        self.assertEqual(set(self.viewer.box_items), expected.boxes)
        for position, item in self.viewer.box_items.items():
            self.assertEqual(
                self.viewer.canvas.coords(item), list(self.viewer._bounds(position))
            )
        self.assertEqual(
            self.viewer.canvas.coords(self.viewer.robot_item),
            list(self.viewer._bounds(expected.robot, padding=2)),
        )

    def test_play_finishes_and_pause_cancels_scheduled_moves(self):
        self.viewer.toggle_play()
        self.viewer.pause()
        self.root.update()
        self.assertEqual(self.viewer.move_index, 0)
        self.assertIsNone(self.viewer.timer)
        self.viewer.speed.set(500)
        self.viewer.toggle_play()
        deadline = time.monotonic() + 2
        while self.viewer.playing and time.monotonic() < deadline:
            self.root.update()
            time.sleep(0.001)
        self.assertFalse(self.viewer.playing)
        self.assertIsNone(self.viewer.timer)
        self.assertEqual(self.viewer.move_index, 4)
        self.assertEqual(self.viewer.warehouse.render(), simulate(EXAMPLE).render())
        self.assertIn("Finished", self.viewer.status.get())

    def test_restart_returns_to_start_and_stops_playback(self):
        self.viewer.step()
        self.viewer.toggle_play()
        self.viewer.restart()
        self.root.update()
        expected, _ = parse_input(EXAMPLE)
        self.assertFalse(self.viewer.playing)
        self.assertIsNone(self.viewer.timer)
        self.assertEqual(self.viewer.move_index, 0)
        self.assertEqual(self.viewer.warehouse.render(), expected.render())

    def test_part_switch_resets_and_renders_wide_boxes(self):
        self.viewer.step()
        self.viewer.toggle_play()
        self.viewer.part.set("2")
        self.viewer.part_selector.event_generate("<<ComboboxSelected>>")
        self.root.update()
        expected, _ = parse_input(EXAMPLE, wide=True)
        self.assertFalse(self.viewer.playing)
        self.assertEqual(self.viewer.move_index, 0)
        self.assertEqual(self.viewer.warehouse.render(), expected.render())
        self.viewer.step()
        self.viewer.step()
        expected.run(">>")
        self.assertEqual(self.viewer.warehouse.render(), expected.render())
        self.assertEqual(set(self.viewer.box_items), expected.boxes)
        for position, item in self.viewer.box_items.items():
            self.assertEqual(
                self.viewer.canvas.coords(item),
                list(self.viewer._bounds(position, width=2)),
            )


if __name__ == "__main__":
    unittest.main()
