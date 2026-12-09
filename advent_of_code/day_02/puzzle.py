"""
Advent of Code Puzzle.
Day 2: Fulminating Farmland
"""

import pathlib
from argparse import Namespace
from collections.abc import Iterable
from pathlib import Path
from typing import Any


WAYPOINTS = "roygbv"
WAYPOINT_DISTANCE: dict[str, dict[str, int]] = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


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
            yield from line.strip()


def solve_pt1(data: Iterable[str]) -> int:
    """
    Solve the part one puzzle.
    """
    current_position = "r"
    distance_travelled = 0
    for next_position in data:
        if not next_position:
            continue
        distance_travelled += WAYPOINT_DISTANCE[current_position][next_position]
        current_position = next_position

    return distance_travelled


def solve_pt2(data: Iterable[str]) -> int:
    """
    Solve the part two puzzle.
    """
    new_program = ""
    data = list(data)
    for waypoint in "rvbgyo":
        count = data.count(waypoint)
        new_program = f"{new_program}{waypoint * count}"

    return solve_pt1(list(new_program))
