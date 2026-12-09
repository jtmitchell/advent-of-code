"""
Unit test for Day 2: Fulminating Farmland
"""

from contextlib import nullcontext

import pytest

from .puzzle import solve_pt1, solve_pt2


@pytest.mark.parametrize(
    "expected_result, data",  # noqa: PT006
    [
        (16, "obbvb"),
        (11, "roygbv"),
        (30, "vbgyor"),
        (35, "vvvvvv"),
    ],
)
def test_puzzle_pt1(expected_result, data) -> None:
    """
    Run a test against the sample input.
    """
    context = pytest.raises(NotImplementedError) if expected_result is None else nullcontext()
    with context:
        result: int = solve_pt1(data)

    if expected_result:
        assert result == expected_result


@pytest.mark.parametrize(
    "expected_result, data",  # noqa: PT006
    [
        (32, "rybryb"),
        (33, "vrvbvg"),
        (55, "groovyyoyo"),
        (103, "roygbvroygbvroygbv"),
    ],
)
def test_puzzle_pt2(expected_result, data) -> None:
    """
    Run a test against the sample input.
    """
    context = pytest.raises(NotImplementedError) if expected_result is None else nullcontext()
    with context:
        result: int = solve_pt2(data)

    if expected_result:
        assert result == expected_result
