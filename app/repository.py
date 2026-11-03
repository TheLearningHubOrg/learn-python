"""Stage 3: protocols and generics (PEP 544 and PEP 695 syntax)."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Protocol


class Repository[K, V](Protocol):
    """Anything with these methods is a Repository. No inheritance needed."""

    def get(self, key: K) -> V | None: ...
    def put(self, key: K, value: V) -> None: ...
    def delete(self, key: K) -> bool: ...
    def __iter__(self) -> Iterator[V]: ...
    def __len__(self) -> int: ...


class InMemoryRepository[K, V]:
    """A dict-backed Repository. Satisfies the protocol structurally."""

    def __init__(self) -> None:
        self._items: dict[K, V] = {}

    def get(self, key: K) -> V | None:
        return self._items.get(key)

    def put(self, key: K, value: V) -> None:
        self._items[key] = value

    def delete(self, key: K) -> bool:
        return self._items.pop(key, None) is not None

    def snapshot(self) -> dict[K, V]:
        """Shallow copy of the storage, used by Catalog.transaction()."""
        return dict(self._items)

    def restore(self, state: dict[K, V]) -> None:
        self._items = dict(state)

    def __iter__(self) -> Iterator[V]:
        # Iterate over a copy so callers may delete while looping.
        return iter(list(self._items.values()))

    def __len__(self) -> int:
        return len(self._items)
