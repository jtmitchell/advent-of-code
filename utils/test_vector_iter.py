"""
Tests for the Vector class and the iterator helpers.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, dataclass
from typing import TYPE_CHECKING, Any

import pytest

from .iter import grouper, pairwise
from .vector import Vector

if TYPE_CHECKING:
    from collections.abc import Iterator


@dataclass(frozen=True)
class Vector3(Vector):
    """
    Subclass used to check that Self is preserved by the operators.
    """


# ---------------------------------------------------------------------------
# Vector
# ---------------------------------------------------------------------------


def test_vector_defaults_to_origin() -> None:
    assert Vector() == Vector(0, 0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Vector(1, 2), Vector(3, 4), Vector(4, 6)),
        (Vector(0, 0), Vector(5, -5), Vector(5, -5)),
        (Vector(-1, -2), Vector(1, 2), Vector(0, 0)),
    ],
)
def test_vector_add(a: Vector, b: Vector, expected: Vector) -> None:
    assert a + b == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Vector(3, 4), Vector(1, 2), Vector(2, 2)),
        (Vector(0, 0), Vector(5, -5), Vector(-5, 5)),
        (Vector(1, 1), Vector(1, 1), Vector(0, 0)),
    ],
)
def test_vector_sub(a: Vector, b: Vector, expected: Vector) -> None:
    assert a - b == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Vector(1, 2), Vector(3, 4), 11),
        (Vector(1, 0), Vector(0, 1), 0),  # perpendicular vectors
        (Vector(2, 3), Vector(0, 0), 0),
        (Vector(-1, 2), Vector(3, -4), -11),
    ],
)
def test_vector_mul_is_dot_product(a: Vector, b: Vector, expected: int) -> None:
    result = a * b

    assert result == expected
    assert isinstance(result, int)


def test_vector_mul_is_commutative() -> None:
    a, b = Vector(1, 2), Vector(3, 4)

    assert a * b == b * a


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Vector(1, 2), Vector(3, 4), -2),
        (Vector(3, 4), Vector(1, 2), 2),  # swapping operands flips the sign
        (Vector(1, 0), Vector(0, 1), 1),
        (Vector(2, 4), Vector(1, 2), 0),  # parallel vectors
    ],
)
def test_vector_cross(a: Vector, b: Vector, expected: int) -> None:
    assert a.cross(b) == expected


def test_vector_iter_and_unpacking() -> None:
    v = Vector(1, 2)
    x, y = v

    assert list(v) == [1, 2]
    assert (x, y) == (1, 2)


def test_vector_is_frozen() -> None:
    v = Vector(1, 2)

    with pytest.raises(FrozenInstanceError):
        v.x = 5  # type: ignore[misc]


def test_vector_is_hashable_and_equal_vectors_collapse() -> None:
    assert len({Vector(1, 2), Vector(1, 2), Vector(2, 1)}) == 2


def test_vector_add_and_sub_preserve_subclass() -> None:
    a, b = Vector3(1, 2), Vector3(3, 4)

    assert type(a + b) is Vector3
    assert type(a - b) is Vector3


def test_vector_operators_do_not_mutate_operands() -> None:
    a, b = Vector(1, 2), Vector(3, 4)
    _ = a + b, a - b, a * b, a.cross(b)

    assert (a, b) == (Vector(1, 2), Vector(3, 4))


# ---------------------------------------------------------------------------
# grouper
# ---------------------------------------------------------------------------


def test_grouper_ignore_drops_incomplete_chunk() -> None:
    assert list(grouper("ABCDEFG", 3, incomplete="ignore")) == [
        ("A", "B", "C"),
        ("D", "E", "F"),
    ]


def test_grouper_default_is_ignore() -> None:
    assert list(grouper("ABCDEFG", 3)) == list(grouper("ABCDEFG", 3, incomplete="ignore"))


def test_grouper_fill_uses_fillvalue() -> None:
    result = list(grouper("ABCDEFG", 3, incomplete="fill", fillvalue="x"))

    assert result == [("A", "B", "C"), ("D", "E", "F"), ("G", "x", "x")]


def test_grouper_fill_defaults_to_none() -> None:
    result = list(grouper("ABCDEFG", 3, incomplete="fill"))

    assert result[-1] == ("G", None, None)


def test_grouper_strict_raises_on_incomplete_chunk() -> None:
    with pytest.raises(ValueError, match="shorter than argument"):
        list(grouper("ABCDEFG", 3, incomplete="strict"))


@pytest.mark.parametrize("incomplete", ["strict", "ignore", "fill"])
def test_grouper_exact_multiple_never_pads_or_raises(incomplete: str) -> None:
    result = list(grouper("ABCDEF", 3, incomplete=incomplete))  # type: ignore[call-overload]

    assert result == [("A", "B", "C"), ("D", "E", "F")]


def test_grouper_invalid_incomplete_raises_value_error() -> None:
    kwargs: dict[str, Any] = {"incomplete": "bogus"}

    with pytest.raises(ValueError, match="Expected fill, strict, or ignore"):
        grouper("ABC", 2, **kwargs)


@pytest.mark.parametrize("incomplete", ["strict", "ignore", "fill"])
def test_grouper_empty_iterable_yields_nothing(incomplete: str) -> None:
    assert list(grouper([], 3, incomplete=incomplete)) == []  # type: ignore[call-overload]


def test_grouper_chunk_size_one() -> None:
    assert list(grouper("ABC", 1)) == [("A",), ("B",), ("C",)]


def test_grouper_accepts_one_shot_iterators() -> None:
    def numbers() -> Iterator[int]:
        yield from range(6)

    assert list(grouper(numbers(), 2)) == [(0, 1), (2, 3), (4, 5)]


def test_grouper_is_lazy() -> None:
    def endless() -> Iterator[int]:
        n = 0
        while True:
            yield n
            n += 1

    chunks = grouper(endless(), 2)

    assert next(chunks) == (0, 1)
    assert next(chunks) == (2, 3)


# ---------------------------------------------------------------------------
# pairwise (sliding window)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("data", "n", "expected"),
    [
        ("ABCD", 2, [("A", "B"), ("B", "C"), ("C", "D")]),
        ("ABCDE", 3, [("A", "B", "C"), ("B", "C", "D"), ("C", "D", "E")]),
        ("ABC", 1, [("A",), ("B",), ("C",)]),
        ("ABC", 3, [("A", "B", "C")]),  # window equals length
    ],
)
def test_pairwise_windows(data: str, n: int, expected: list[tuple[str, ...]]) -> None:
    assert list(pairwise(data, n)) == expected


@pytest.mark.parametrize(
    ("data", "n"),
    [
        ("AB", 3),  # window larger than the data
        ("", 2),  # empty input
    ],
)
def test_pairwise_yields_nothing_when_window_does_not_fit(data: str, n: int) -> None:
    assert list(pairwise(data, n)) == []


def test_pairwise_n_two_matches_itertools_pairwise() -> None:
    from itertools import pairwise as std_pairwise

    data = range(10)

    assert list(pairwise(data, 2)) == list(std_pairwise(data))


def test_pairwise_accepts_one_shot_iterators() -> None:
    def numbers() -> Iterator[int]:
        yield from range(4)

    assert list(pairwise(numbers(), 3)) == [(0, 1, 2), (1, 2, 3)]


def test_pairwise_window_count() -> None:
    data = list(range(20))
    n = 5

    assert len(list(pairwise(data, n))) == len(data) - n + 1
