"""
Definition of a Vector class.
"""

from __future__ import annotations

from dataclasses import astuple, dataclass
from typing import TYPE_CHECKING, Self

if TYPE_CHECKING:
    from collections.abc import Iterator


@dataclass(frozen=True)
class Vector:
    """
    Class for the X/Y position.
    """

    x: int = 0
    y: int = 0

    def __add__(self, other: Self) -> Self:
        return type(self)(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Self) -> Self:
        return type(self)(self.x - other.x, self.y - other.y)

    def __mul__(self, other: Self) -> int:
        """
        Dot product.
        """
        return self.x * other.x + self.y * other.y

    def cross(self, other: Self) -> int:
        """
        Z component of the 2D cross product.
        """
        return self.x * other.y - self.y * other.x

    def __iter__(self) -> Iterator[int]:
        return iter(astuple(self))
