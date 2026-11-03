"""Stage 3: a small exception hierarchy.

Callers catch ``CatalogError`` to handle every domain failure at once, or a
subclass to handle one case. Each class also inherits the built-in exception
that best describes it, so ``except KeyError`` keeps working for code that
does not know about this module.
"""

from __future__ import annotations


class CatalogError(Exception):
    """Base class for every error the catalog raises on purpose."""


class InvalidIsbnError(CatalogError, ValueError):
    def __init__(self, raw: str, reason: str) -> None:
        super().__init__(f"invalid ISBN {raw!r}: {reason}")
        self.raw = raw
        self.reason = reason


class BookNotFoundError(CatalogError, KeyError):
    def __init__(self, isbn: str) -> None:
        super().__init__(isbn)
        self.isbn = isbn

    def __str__(self) -> str:
        # KeyError.__str__ would print the repr of the key with quotes.
        return f"no book with ISBN {self.isbn}"


class DuplicateBookError(CatalogError):
    def __init__(self, isbn: str) -> None:
        super().__init__(f"a book with ISBN {isbn} is already on the shelf")
        self.isbn = isbn
