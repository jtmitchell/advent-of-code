"""
Advent of Code Puzzle.
Day 1: Dusty Shed
"""

import pathlib
from argparse import Namespace
from collections.abc import Iterable
from pathlib import Path
from typing import Any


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


def solve_pt1(data: Iterable[str]) -> int:
    """
    Solve the part one puzzle.
    """
    counter: dict[int, int] = {}
    for id in sorted(data):
        if id.isnumeric():
            id = int(id)
            counter[id] = counter[id] + 1 if id in counter else 1

    if counter:
        sort_counter = sorted(counter.items(), key=lambda item: item[1], reverse=True)
        return sort_counter[0][0] * sort_counter[1][0] * sort_counter[2][0]
    return 0


def solve_pt2(data: Iterable[str]) -> int:
    """
    Solve the part two puzzle.
    """
    counter: dict[int, int] = {}
    for id in sorted(data):
        if id.isnumeric():
            id = int(id)
            counter[id] = counter[id] + 1 if id in counter else 1

    if counter:
        sort_counter = sorted(counter.items(), key=lambda item: item[1], reverse=False)
        return sort_counter[0][0] * sort_counter[1][0] * sort_counter[2][0]
    return 0
