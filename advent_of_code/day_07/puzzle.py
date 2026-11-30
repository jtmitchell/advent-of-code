"""
Advent of Code Puzzle.
Day 7: Laboratories
"""

import pathlib
from argparse import Namespace
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from .models import Room


def run_puzzle(args: Namespace) -> None:
    """
    Run the puzzle.
    """

    input_file: Path = pathlib.Path(__file__).with_name(name="input.txt")
    data: Any = load_data(datafile=input_file)

    # Print the solution
    result: int = solve_pt1(data) if not args.part2 else solve_pt2(data)
    print(f"Result is {result}")


def load_data(datafile: Path) -> Iterable[str]:
    """
    Load the puzzle data.
    """
    print(f"loading {datafile}")
    with open(file=datafile, encoding="utf8") as fh:
        for line in fh:
            yield line.strip()


def solve_pt1_legacy(data: Iterable[str]) -> int:
    """
    Solve the part one puzzle.
    """
    room = Room()

    for line_num, line in enumerate(data):
        room.add_line(line=line, line_num=line_num)

    room.activate_beam()
    return len(room.splits)


def solve_pt1(data: Iterable[str]) -> int:
    """
    Solve the part one puzzle using iterative beam simulation.
    """
    grid = list(data)
    height = len(grid)
    width = len(grid[0]) if height else 0

    start: tuple[int, int] | None = None
    splitters: set[tuple[int, int]] = set()

    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == "S":
                start = (x, y)
            elif ch == "^":
                splitters.add((x, y))

    if start is None:
        return 0

    beam_starts: list[tuple[int, int]] = [start]
    visited: set[tuple[int, int]] = {start}
    splits: set[tuple[int, int]] = set()

    while beam_starts:
        x, y = beam_starts.pop()

        y += 1
        while y < height:
            if (x, y) in splitters:
                splits.add((x, y))
                for dx in (-1, 1):
                    nx = x + dx
                    if 0 <= nx < width and (nx, y) not in visited:
                        visited.add((nx, y))
                        beam_starts.append((nx, y))
                break
            y += 1

    return len(splits)


def solve_pt2(data: Iterable[str]) -> int:
    """
    Solve the part two puzzle.
    """
    raise NotImplementedError()
