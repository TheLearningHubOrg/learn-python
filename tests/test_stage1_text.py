"""Stage 1: values, strings, numbers and control flow (app/text.py)."""

from decimal import Decimal

import pytest

from app.errors import CatalogError, InvalidIsbnError
from app.text import format_price, normalize_isbn, parse_command, parse_price, reading_time, slugify


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("978-0-306-40615-7", "9780306406157"),
        ("978 1 4919 4600 8", "9781491946008"),
        ("9780134685991", "9780134685991"),
    ],
)
def test_normalize_isbn_accepts_valid_forms(raw: str, expected: str) -> None:
    assert normalize_isbn(raw) == expected


@pytest.mark.parametrize("raw", ["978030640615", "978-0-306-40615-8", "97803064061ab"])
def test_normalize_isbn_rejects_bad_input(raw: str) -> None:
    with pytest.raises(InvalidIsbnError) as info:
        normalize_isbn(raw)
    # The domain error is also a ValueError and a CatalogError.
    assert isinstance(info.value, ValueError)
    assert isinstance(info.value, CatalogError)


def test_slugify_strips_accents_and_punctuation() -> None:
    assert slugify("Fluent Python, 2nd Ed.") == "fluent-python-2nd-ed"
    assert slugify("  Café   Society ") == "cafe-society"


def test_parse_price_avoids_float_error() -> None:
    assert 0.1 + 0.2 != 0.3
    assert parse_price(0.1) + parse_price(0.2) == Decimal("0.30")
    assert parse_price("2.675") == Decimal("2.68")  # half-up, not banker's rounding
    with pytest.raises(ValueError, match="negative"):
        parse_price("-1")
    with pytest.raises(ValueError, match="not a price"):
        parse_price("ten")


def test_format_price_uses_thousands_separator() -> None:
    assert format_price(Decimal("1234.5")) == "USD 1,234.50"


@pytest.mark.parametrize(
    ("pages", "expected"), [(10, "under an hour"), (80, "2 h"), (90, "about 3 h")]
)
def test_reading_time(pages: int, expected: str) -> None:
    assert reading_time(pages) == expected


def test_reading_time_rejects_zero() -> None:
    with pytest.raises(ValueError, match="positive"):
        reading_time(0)


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("add 9780306406157 Signals and Systems", ("add", "9780306406157", "Signals and Systems")),
        ("rm 9780306406157", ("remove", "9780306406157")),
        ("list", ("list",)),
        ("find fluent python", ("find", "fluent python")),
        ("   ", ("noop",)),
    ],
)
def test_parse_command(line: str, expected: tuple[str, ...]) -> None:
    assert parse_command(line) == expected


@pytest.mark.parametrize("line", ["add 9780306406157", "explode now"])
def test_parse_command_rejects_unknown(line: str) -> None:
    with pytest.raises(ValueError, match="unknown or incomplete"):
        parse_command(line)
