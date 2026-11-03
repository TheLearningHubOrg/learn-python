"""Stage 2: functions, collections, generators and context managers."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from decimal import Decimal
from itertools import batched

from app.errors import BookNotFoundError, DuplicateBookError
from app.models import Book, Status
from app.repository import InMemoryRepository
from app.text import normalize_isbn

type Predicate = Callable[[Book], bool]


class Catalog:
    """The bookshelf. Storage is injected so tests can swap it."""

    def __init__(self, repo: InMemoryRepository[str, Book] | None = None) -> None:
        # Never write `repo=InMemoryRepository()` in the signature: the default
        # would be built once and shared by every Catalog.
        self._repo = repo if repo is not None else InMemoryRepository[str, Book]()

    # ---- CRUD ------------------------------------------------------------
    def add(self, book: Book) -> Book:
        if self._repo.get(book.isbn) is not None:
            raise DuplicateBookError(book.isbn)
        self._repo.put(book.isbn, book)
        return book

    def add_many(self, books: Iterable[Book]) -> int:
        """Add every book or none of them."""
        with self.transaction():
            count = 0
            for book in books:
                self.add(book)
                count += 1
        return count

    def get(self, isbn: str) -> Book:
        key = normalize_isbn(isbn)
        if (book := self._repo.get(key)) is None:
            raise BookNotFoundError(key)
        return book

    def set_status(self, isbn: str, status: Status | str) -> Book:
        updated = self.get(isbn).with_status(status)
        self._repo.put(updated.isbn, updated)
        return updated

    def remove(self, isbn: str) -> None:
        key = normalize_isbn(isbn)
        if not self._repo.delete(key):
            raise BookNotFoundError(key)

    def __len__(self) -> int:
        return len(self._repo)

    def __iter__(self) -> Iterator[Book]:
        return iter(self._repo)

    def __contains__(self, isbn: object) -> bool:
        return isinstance(isbn, str) and self._repo.get(isbn) is not None

    # ---- queries ---------------------------------------------------------
    def search(
        self,
        query: str = "",
        *,
        status: Status | None = None,
        tags: Iterable[str] = (),
        where: Predicate | None = None,
    ) -> list[Book]:
        """Filter books. Everything after * is keyword-only."""
        needle = query.casefold()
        wanted_tags = {t.lower() for t in tags}
        results = [
            b
            for b in self
            if needle in b.title.casefold() or needle in b.author.casefold()
            if status is None or b.status is status
            if wanted_tags <= b.tags
            if where is None or where(b)
        ]
        return sorted(results, key=lambda b: (b.author.casefold(), b.title.casefold()))

    def by_author(self) -> dict[str, list[str]]:
        groups: defaultdict[str, list[str]] = defaultdict(list)
        for book in self.search():
            groups[book.author].append(book.title)
        return dict(groups)

    def stats(self) -> dict[str, object]:
        books = list(self)
        tag_counts = Counter(tag for b in books for tag in b.tags)
        status_counts = Counter(b.status.value for b in books)
        total_value = sum((b.price for b in books), start=Decimal("0.00"))
        return {
            "books": len(books),
            "pages": sum(b.pages for b in books),
            "value": str(total_value),
            "by_status": {s.value: status_counts.get(s.value, 0) for s in Status},
            "top_tags": tag_counts.most_common(3),
        }

    def pages(self, size: int) -> Iterator[list[Book]]:
        """Yield the sorted shelf in chunks of ``size``. Lazy: one page at a time."""
        if size < 1:
            raise ValueError("page size must be at least 1")
        for chunk in batched(self.search(), size):
            yield list(chunk)

    # ---- resources -------------------------------------------------------
    @contextmanager
    def transaction(self) -> Iterator[Catalog]:
        """Roll the shelf back if the block raises. The exception still propagates."""
        saved = self._repo.snapshot()
        try:
            yield self
        except BaseException:
            self._repo.restore(saved)
            raise


def seed() -> Catalog:
    """A small shelf used by the API on startup and by the README examples."""
    shelf = Catalog()
    shelf.add_many(
        [
            Book(isbn="978-1-4919-4600-8", title="Fluent Python", author="Luciano Ramalho",
                 pages=792, price="49.99", tags={"python", "advanced"}),
            Book(isbn="978-0-13-468599-1", title="Effective Java", author="Joshua Bloch",
                 pages=412, price="44.99", status=Status.DONE, tags={"java"}),
            Book(isbn="978-0-306-40615-7", title="Signals and Systems", author="A. Author",
                 pages=120, tags={"math"}),
        ]
    )
    return shelf
