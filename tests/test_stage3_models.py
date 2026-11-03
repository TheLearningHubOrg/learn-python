"""Stage 3: classes, dataclasses, exceptions, protocols and generics."""

import dataclasses
import sys
from decimal import Decimal

import pytest

from app.errors import BookNotFoundError, CatalogError, DuplicateBookError, InvalidIsbnError
from app.models import Book, Status
from app.repository import InMemoryRepository, Repository


def book(**overrides: object) -> Book:
    data: dict[str, object] = {
        "isbn": "978-0-306-40615-7",
        "title": "Signals",
        "author": "A. Author",
        "pages": 120,
    }
    data.update(overrides)
    return Book(**data)  # type: ignore[arg-type]


def test_post_init_normalises_fields() -> None:
    b = book(price="9.999", tags={"Math", "MATH", "dsp"}, status="done")
    assert b.isbn == "9780306406157"
    assert b.price == Decimal("10.00")
    assert b.tags == frozenset({"math", "dsp"})
    assert b.status is Status.DONE


def test_book_is_frozen_and_hashable() -> None:
    b = book()
    with pytest.raises(dataclasses.FrozenInstanceError):
        b.title = "Changed"  # type: ignore[misc]
    assert len({b, book()}) == 1  # equal values, equal hashes


def test_book_has_no_instance_dict() -> None:
    b = book()
    assert not hasattr(b, "__dict__")
    assert "isbn" in Book.__slots__


def test_book_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        Book("9780306406157", "Signals", "A. Author", 120)  # type: ignore[misc]


@pytest.mark.parametrize(("field", "value"), [("title", "   "), ("pages", 0)])
def test_book_validation(field: str, value: object) -> None:
    with pytest.raises(ValueError):  # noqa: PT011 - message differs per field
        book(**{field: value})


def test_with_status_returns_a_copy() -> None:
    b = book()
    c = b.with_status(Status.READING)
    assert c is not b
    assert (b.status, c.status) == (Status.WANT, Status.READING)


def test_strenum_compares_with_plain_strings() -> None:
    assert Status.DONE == "done"
    assert f"{Status.READING}" == "reading"
    with pytest.raises(ValueError):  # noqa: PT011 - built-in enum message
        Status("lost")


def test_to_dict_is_json_friendly() -> None:
    d = book(tags={"b", "a"}).to_dict()
    assert d["price"] == "0.00"
    assert d["tags"] == ["a", "b"]


def test_exception_hierarchy_and_mro() -> None:
    assert issubclass(InvalidIsbnError, CatalogError)
    assert issubclass(InvalidIsbnError, ValueError)
    assert BookNotFoundError.__mro__[:3] == (BookNotFoundError, CatalogError, KeyError)
    assert not issubclass(DuplicateBookError, KeyError)


def import_row(raw: str) -> int:
    try:
        return int(raw)
    except ValueError as low:
        err = CatalogError("import failed")
        err.add_note("row 7 of books.csv")
        raise err from low


def test_exception_notes_and_chaining() -> None:
    with pytest.raises(CatalogError) as info:
        import_row("x")
    assert isinstance(info.value.__cause__, ValueError)
    assert info.value.__notes__ == ["row 7 of books.csv"]


def test_repository_generic_and_protocol() -> None:
    repo: Repository[str, int] = InMemoryRepository[str, int]()
    repo.put("a", 1)
    repo.put("b", 2)
    assert repo.get("a") == 1
    assert repo.get("zz") is None
    assert repo.delete("a") is True
    assert repo.delete("a") is False
    assert list(repo) == [2]
    assert len(repo) == 1


def test_pep695_type_params_are_introspectable() -> None:
    (k, v) = InMemoryRepository.__type_params__
    assert (k.__name__, v.__name__) == ("K", "V")


def test_iterating_while_deleting_is_safe() -> None:
    repo = InMemoryRepository[int, int]()
    for i in range(3):
        repo.put(i, i)
    for value in repo:
        repo.delete(value)
    assert len(repo) == 0


def test_refcount_drops_when_last_name_goes() -> None:
    data = [1, 2, 3]
    before = sys.getrefcount(data)
    alias = data
    assert sys.getrefcount(data) == before + 1
    del alias
    assert sys.getrefcount(data) == before
