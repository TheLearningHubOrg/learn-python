"""Stage 2: functions, collections, generators and context managers (app/catalog.py)."""

import inspect

import pytest

from app.catalog import Catalog, seed
from app.errors import BookNotFoundError, DuplicateBookError, InvalidIsbnError
from app.models import Book, Status


def make(isbn: str, title: str, author: str = "Ann", **extra: object) -> Book:
    return Book(isbn=isbn, title=title, author=author, pages=100, **extra)


@pytest.fixture
def shelf() -> Catalog:
    return seed()


def test_seed_has_three_books(shelf: Catalog) -> None:
    assert len(shelf) == 3
    assert "9781491946008" in shelf
    assert 42 not in shelf  # __contains__ ignores non-strings


def test_add_rejects_duplicates(shelf: Catalog) -> None:
    with pytest.raises(DuplicateBookError):
        shelf.add(make("9781491946008", "Copy"))


def test_get_accepts_hyphenated_isbn(shelf: Catalog) -> None:
    assert shelf.get("978-1-4919-4600-8").title == "Fluent Python"


def test_get_missing_raises_keyerror_subclass(shelf: Catalog) -> None:
    with pytest.raises(KeyError):
        shelf.get("9780000000002")
    with pytest.raises(BookNotFoundError, match="no book with ISBN 9780000000002"):
        shelf.get("9780000000002")


def test_search_is_case_insensitive_and_sorted(shelf: Catalog) -> None:
    titles = [b.title for b in shelf.search("PYTHON")]
    assert titles == ["Fluent Python"]
    authors = [b.author for b in shelf.search()]
    assert authors == sorted(authors, key=str.casefold)


def test_search_filters_compose(shelf: Catalog) -> None:
    assert [b.title for b in shelf.search(status=Status.DONE)] == ["Effective Java"]
    assert [b.title for b in shelf.search(tags=["PYTHON"])] == ["Fluent Python"]
    long_books = shelf.search(where=lambda b: b.pages > 400)
    assert {b.title for b in long_books} == {"Fluent Python", "Effective Java"}


def test_search_options_are_keyword_only() -> None:
    params = inspect.signature(Catalog.search).parameters
    assert params["status"].kind is inspect.Parameter.KEYWORD_ONLY
    with pytest.raises(TypeError):
        seed().search("", Status.DONE)  # type: ignore[misc]


def test_by_author_and_stats(shelf: Catalog) -> None:
    assert shelf.by_author()["Joshua Bloch"] == ["Effective Java"]
    stats = shelf.stats()
    assert stats["books"] == 3
    assert stats["pages"] == 792 + 412 + 120
    assert stats["value"] == "94.98"
    assert stats["by_status"] == {"want": 2, "reading": 0, "done": 1}


def test_pages_is_a_lazy_generator(shelf: Catalog) -> None:
    gen = shelf.pages(2)
    assert inspect.isgenerator(gen)
    assert [len(p) for p in gen] == [2, 1]
    with pytest.raises(ValueError, match="at least 1"):
        next(shelf.pages(0))


def test_set_status_replaces_the_record(shelf: Catalog) -> None:
    before = shelf.get("9781491946008")
    after = shelf.set_status("9781491946008", "reading")
    assert before.status is Status.WANT  # the old frozen object is unchanged
    assert after.status is Status.READING
    assert shelf.get("9781491946008") is after


def test_remove(shelf: Catalog) -> None:
    shelf.remove("9780306406157")
    assert len(shelf) == 2
    with pytest.raises(BookNotFoundError):
        shelf.remove("9780306406157")


def test_add_many_is_all_or_nothing(shelf: Catalog) -> None:
    batch = [make("9780134685991", "Duplicate of Effective Java")]
    with pytest.raises(DuplicateBookError):
        shelf.add_many([make("9781492056355", "New Book"), *batch])
    assert "9781492056355" not in shelf
    assert len(shelf) == 3


def remove_then_fail(shelf: Catalog) -> None:
    with shelf.transaction():
        shelf.remove("9780306406157")
        raise RuntimeError("boom")


def test_transaction_rolls_back_on_any_error(shelf: Catalog) -> None:
    with pytest.raises(RuntimeError, match="boom"):
        remove_then_fail(shelf)
    assert len(shelf) == 3


def test_separate_catalogs_do_not_share_storage() -> None:
    a, b = Catalog(), Catalog()
    a.add(make("9780306406157", "Only in A"))
    assert len(b) == 0


def test_bad_isbn_in_get() -> None:
    with pytest.raises(InvalidIsbnError):
        Catalog().get("nope")
