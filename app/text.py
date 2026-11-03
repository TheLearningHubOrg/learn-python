"""Stage 1: values, strings, numbers and control flow."""

from __future__ import annotations

import re
import unicodedata
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from app.errors import InvalidIsbnError

_NON_WORD = re.compile(r"[^a-z0-9]+")
CENT = Decimal("0.01")


def normalize_isbn(raw: str) -> str:
    """Return a bare 13-digit ISBN or raise InvalidIsbnError.

    Hyphens and spaces are ignored, so "978-0-306-40615-7" and
    "9780306406157" are the same book.
    """
    digits = raw.replace("-", "").replace(" ", "").strip()
    if len(digits) != 13 or not digits.isdigit():
        raise InvalidIsbnError(raw, "an ISBN-13 has exactly 13 digits")
    # Weights alternate 1, 3, 1, 3 ... and the weighted sum must end in 0.
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(digits))
    if total % 10 != 0:
        raise InvalidIsbnError(raw, "check digit does not match")
    return digits


def slugify(title: str) -> str:
    """Turn "Fluent Python, 2nd Ed." into "fluent-python-2nd-ed"."""
    ascii_only = (
        unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    )
    return _NON_WORD.sub("-", ascii_only.lower()).strip("-")


def parse_price(raw: str | int | float | Decimal) -> Decimal:
    """Parse a price into a Decimal rounded to cents.

    Floats go through ``str`` first: ``Decimal(0.1)`` keeps the binary
    rounding error, ``Decimal(str(0.1))`` does not.
    """
    try:
        value = Decimal(str(raw)).quantize(CENT, rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise ValueError(f"not a price: {raw!r}") from exc
    if value < 0:
        raise ValueError(f"price cannot be negative: {value}")
    return value


def format_price(value: Decimal, currency: str = "USD") -> str:
    """Format with a thousands separator: Decimal("1234.5") -> "USD 1,234.50"."""
    return f"{currency} {value:,.2f}"


def reading_time(pages: int, pages_per_hour: int = 40) -> str:
    """Describe how long a book takes to read, using early returns and divmod."""
    if pages <= 0:
        raise ValueError("pages must be positive")
    hours, rest = divmod(pages, pages_per_hour)
    if hours == 0:
        return "under an hour"
    if rest == 0:
        return f"{hours} h"
    return f"about {hours + 1} h"


def parse_command(line: str) -> tuple[str, ...]:
    """Parse a tiny shelf command language with structural pattern matching.

    >>> parse_command("add 9780306406157 Signals")
    ('add', '9780306406157', 'Signals')
    """
    match line.split():
        case ["add", isbn, *title_words] if title_words:
            return ("add", isbn, " ".join(title_words))
        case ["remove" | "rm", isbn]:
            return ("remove", isbn)
        case ["list"]:
            return ("list",)
        case ["find", *words] if words:
            return ("find", " ".join(words))
        case []:
            return ("noop",)
        case [verb, *_]:
            raise ValueError(f"unknown or incomplete command: {verb!r}")
    raise AssertionError("unreachable")  # pragma: no cover
