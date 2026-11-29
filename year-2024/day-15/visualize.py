import argparse
import tkinter as tk
from pathlib import Path
from tkinter import ttk
from typing import Optional

from solution import Position, parse_input


class WarehouseViewer:
    def __init__(self, root: tk.Tk, text: str, part: int = 1):
        self.root = root
        self.text = text
        self.part = tk.StringVar(root, value=str(part))
        self.speed = tk.DoubleVar(root, value=60)
        self.speed_label = tk.StringVar(root, value="Speed: 60 moves/s")
        self.status = tk.StringVar(root)
        self.playing = False
        self.timer: Optional[str] = None
        self.move_index = 0
        self.box_items: dict[Position, int] = {}
        self.warehouse, self.moves = parse_input(text, wide=part == 2)

        root.resizable(False, False)
        root.protocol("WM_DELETE_WINDOW", self.close)
        controls = ttk.Frame(root, padding=10)
        controls.pack(fill="x")
        ttk.Label(controls, text="Part:").pack(side="left")
        self.part_selector = ttk.Combobox(
            controls, textvariable=self.part, values=("1", "2"),
            width=3, state="readonly",
        )
        self.part_selector.pack(side="left", padx=(4, 12))
        self.part_selector.bind("<<ComboboxSelected>>", lambda event: self.restart())
        self.play_button = ttk.Button(controls, text="Play", command=self.toggle_play)
        self.play_button.pack(side="left")
        ttk.Button(controls, text="Step", command=self.step).pack(side="left", padx=4)
        ttk.Button(controls, text="Restart", command=self.restart).pack(side="left")
        ttk.Label(controls, textvariable=self.speed_label).pack(side="left", padx=12)
        ttk.Scale(
            controls, from_=1, to=500, variable=self.speed,
            command=self._speed_changed, length=180,
        ).pack(side="left")

        self.canvas = tk.Canvas(root, background="#111827", highlightthickness=0)
        self.canvas.pack(padx=10, pady=(0, 10))
        footer = ttk.Frame(root, padding=(10, 0, 10, 10))
        footer.pack(fill="x")
        ttk.Label(footer, textvariable=self.status).pack(anchor="w")
        self.progress = ttk.Progressbar(footer, mode="determinate")
        self.progress.pack(fill="x", pady=6)
        legend = ttk.Frame(footer)
        legend.pack(anchor="w")
        for label, color in (("Robot", "#0891b2"), ("Boxes", "#b45309"), ("Walls", "#6b7280")):
            ttk.Label(legend, text=label, foreground=color).pack(side="left", padx=(0, 16))
        self._draw_initial()
        self._update_status()

    def _bounds(
        self, position: Position, width: int = 1, padding: int = 1
    ) -> tuple[int, int, int, int]:
        x, y = position
        size = self.cell_size
        return (
            x * size + padding, y * size + padding,
            (x + width) * size - padding, (y + 1) * size - padding,
        )

    def _draw_initial(self) -> None:
        warehouse = self.warehouse
        self.root.title(f"Advent of Code 2024 Day 15 - Part {self.part.get()}")
        self.cell_size = max(4, min(
            24,
            (self.root.winfo_screenwidth() - 80) // warehouse.width,
            (self.root.winfo_screenheight() - 180) // warehouse.height,
        ))
        self.canvas.delete("all")
        self.canvas.configure(
            width=warehouse.width * self.cell_size,
            height=warehouse.height * self.cell_size,
        )
        for x, y in warehouse.walls:
            self.canvas.create_rectangle(
                *self._bounds((x, y), padding=0),
                fill="#6b7280", outline="#374151",
            )
        self.box_items = {
            position: self.canvas.create_rectangle(
                *self._bounds(position, width=warehouse.box_width),
                fill="#f59e0b", outline="#fcd34d",
            )
            for position in warehouse.boxes
        }
        self.robot_item = self.canvas.create_oval(
            *self._bounds(warehouse.robot, padding=2),
            fill="#22d3ee", outline="#a5f3fc",
        )
        self.root.geometry("")

    def _draw_changes(self) -> None:
        old_positions = set(self.box_items)
        removed = old_positions - self.warehouse.boxes
        added = self.warehouse.boxes - old_positions
        for old, new in zip(sorted(removed), sorted(added)):
            item = self.box_items.pop(old)
            self.canvas.coords(item, *self._bounds(new, width=self.warehouse.box_width))
            self.box_items[new] = item
        self.canvas.coords(
            self.robot_item, *self._bounds(self.warehouse.robot, padding=2)
        )

    def _update_status(self) -> None:
        if self.move_index == len(self.moves):
            state = "Finished"
        elif self.playing:
            state = "Playing"
        else:
            state = "Paused" if self.move_index else "Ready"
        if self.move_index:
            state += f" (last move: {self.moves[self.move_index - 1]})"
        self.status.set(
            f"{state} | Move {self.move_index}/{len(self.moves)}"
            f" | GPS: {self.warehouse.gps_sum()}"
        )
        self.progress.configure(maximum=max(1, len(self.moves)), value=self.move_index)

    def _speed_changed(self, value: str) -> None:
        self.speed_label.set(f"Speed: {round(float(value))} moves/s")

    def _advance(self) -> None:
        if self.move_index == len(self.moves):
            return
        self.warehouse.move(self.moves[self.move_index])
        self.move_index += 1
        self._draw_changes()
        self._update_status()
        if self.move_index == len(self.moves):
            self.pause()

    def _schedule(self) -> None:
        delay = max(1, round(1000 / self.speed.get()))
        self.timer = self.root.after(delay, self._tick)

    def _tick(self) -> None:
        self.timer = None
        if self.playing:
            self._advance()
            if self.playing:
                self._schedule()

    def toggle_play(self) -> None:
        if self.playing:
            self.pause()
            return
        if self.move_index == len(self.moves):
            self.restart()
        if not self.moves:
            return
        self.playing = True
        self.play_button.configure(text="Pause")
        self._update_status()
        self._schedule()

    def pause(self) -> None:
        self.playing = False
        if self.timer is not None:
            self.root.after_cancel(self.timer)
            self.timer = None
        self.play_button.configure(text="Play")
        self._update_status()

    def step(self) -> None:
        self.pause()
        self._advance()

    def restart(self) -> None:
        self.pause()
        self.warehouse, self.moves = parse_input(self.text, wide=self.part.get() == "2")
        self.move_index = 0
        self._draw_initial()
        self._update_status()

    def close(self) -> None:
        self.pause()
        self.root.destroy()


def main() -> None:
    parser = argparse.ArgumentParser(description="Graphical Day 15 warehouse playback")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--part", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        parse_input(text)
        root = tk.Tk()
    except (OSError, ValueError, tk.TclError) as error:
        parser.error(str(error))
    WarehouseViewer(root, text, part=args.part)
    root.mainloop()


if __name__ == "__main__":
    main()
