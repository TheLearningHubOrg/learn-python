"""HTTP API for the bookshelf (FastAPI + Pydantic v2).

Run locally:   python -m app              (reads PORT, default 8000)
Run in Docker: docker run -p 8000:8000 learn-python
"""

from __future__ import annotations

import platform
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from decimal import Decimal
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app import __version__
from app.catalog import Catalog, seed
from app.errors import BookNotFoundError, CatalogError, DuplicateBookError
from app.models import Book, Status


class BookIn(BaseModel):
    isbn: str = Field(min_length=13, max_length=17, examples=["978-0-306-40615-7"])
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=120)
    pages: int = Field(gt=0, le=20_000)
    price: Decimal = Field(default=Decimal("0.00"), ge=0, decimal_places=2)
    status: Status = Status.WANT
    tags: list[str] = Field(default_factory=list, max_length=10)


class StatusIn(BaseModel):
    status: Status


def create_app(catalog: Catalog | None = None) -> FastAPI:
    """Application factory: tests pass their own Catalog, production seeds one."""

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.catalog = catalog if catalog is not None else seed()
        yield

    api = FastAPI(title="Bookshelf", version=__version__, lifespan=lifespan)

    def shelf(request: Request) -> Catalog:
        return request.app.state.catalog

    @api.exception_handler(CatalogError)
    async def catalog_error(_: Request, exc: CatalogError) -> JSONResponse:
        if isinstance(exc, BookNotFoundError):
            code = 404
        elif isinstance(exc, DuplicateBookError):
            code = 409
        else:
            code = 422
        return JSONResponse({"detail": str(exc)}, status_code=code)

    @api.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__, "python": platform.python_version()}

    @api.get("/books")
    async def list_books(
        request: Request,
        q: str = "",
        status: Status | None = None,
        tag: Annotated[list[str], Query()] = [],  # noqa: B006 - FastAPI copies defaults
        page: Annotated[int, Query(ge=1)] = 1,
        size: Annotated[int, Query(ge=1, le=100)] = 20,
    ) -> dict[str, object]:
        found = shelf(request).search(q, status=status, tags=tag)
        start = (page - 1) * size
        return {
            "total": len(found),
            "page": page,
            "items": [b.to_dict() for b in found[start : start + size]],
        }

    @api.post("/books", status_code=201)
    async def add_book(request: Request, body: BookIn) -> dict[str, object]:
        try:
            book = Book(**body.model_dump(exclude={"tags"}), tags=frozenset(body.tags))
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        return shelf(request).add(book).to_dict()

    @api.get("/books/{isbn}")
    async def get_book(request: Request, isbn: str) -> dict[str, object]:
        return shelf(request).get(isbn).to_dict()

    @api.put("/books/{isbn}/status")
    async def set_status(request: Request, isbn: str, body: StatusIn) -> dict[str, object]:
        return shelf(request).set_status(isbn, body.status).to_dict()

    @api.delete("/books/{isbn}", status_code=204)
    async def delete_book(request: Request, isbn: str) -> None:
        shelf(request).remove(isbn)

    @api.get("/stats")
    async def stats(request: Request) -> dict[str, object]:
        return shelf(request).stats()

    return api


app = create_app()
