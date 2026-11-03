"""Stage 3: data modelling with enums and dataclasses."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from decimal import Decimal
from enum import StrEnum
from typing import Self

from app.text import normalize_isbn, parse_price


class Status(StrEnum):
    """Reading status. StrEnum members compare equal to their string value."""

    WANT = "want"
    READING = "reading"
    DONE = "done"


@dataclass(frozen=True, slots=True, kw_only=True)
class Book:
    """An immutable book record.

    frozen=True  -> assignments raise FrozenInstanceError and __hash__ is generated
    slots=True   -> no per-instance __dict__, smaller objects
    kw_only=True -> Book(isbn=..., title=...) only, no positional mix-ups
    """

    isbn: str
    title: str
    author: str
    pages: int
    price: Decimal = Decimal("0.00")
    status: Status = Status.WANT
    tags: frozenset[str] = field(default_factory=frozenset)

    def __post_init__(self) -> None:
        # A frozen dataclass cannot use self.x = ..., so normalised values are
        # written with object.__setattr__, which bypasses the frozen guard.
        object.__setattr__(self, "isbn", normalize_isbn(self.isbn))
        object.__setattr__(self, "price", parse_price(self.price))
        object.__setattr__(self, "tags", frozenset(t.lower() for t in self.tags))
        object.__setattr__(self, "status", Status(self.status))
        if not self.title.strip():
            raise ValueError("title must not be empty")
        if self.pages <= 0:
            raise ValueError("pages must be positive")

    def with_status(self, status: Status | str) -> Self:
        """Return a copy with a new status. The original is untouched."""
        return replace(self, status=Status(status))

    def to_dict(self) -> dict[str, object]:
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "pages": self.pages,
            "price": str(self.price),
            "status": self.status.value,
            "tags": sorted(self.tags),
        }
