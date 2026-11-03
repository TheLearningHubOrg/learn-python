"""HTTP API for the starter project (app/main.py)."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.catalog import seed
from app.main import create_app


@pytest.fixture
def client() -> Iterator[TestClient]:
    # The context manager runs the lifespan, so each test gets a fresh shelf.
    with TestClient(create_app(seed())) as c:
        yield c


def test_health(client: TestClient) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_list_and_filter(client: TestClient) -> None:
    assert client.get("/books").json()["total"] == 3
    done = client.get("/books", params={"status": "done"}).json()
    assert [b["title"] for b in done["items"]] == ["Effective Java"]
    paged = client.get("/books", params={"size": 2, "page": 2}).json()
    assert len(paged["items"]) == 1


def test_create_get_and_conflict(client: TestClient) -> None:
    body = {"isbn": "978-0-13-468599-1", "title": "Dup", "author": "X", "pages": 10}
    assert client.post("/books", json=body).status_code == 409
    body["isbn"] = "9781492056355"
    created = client.post("/books", json=body | {"tags": ["New"], "price": "12.5"})
    assert created.status_code == 201
    assert created.json()["tags"] == ["new"]
    assert client.get("/books/978-1-4920-5635-5").json()["title"] == "Dup"


def test_validation_errors(client: TestClient) -> None:
    bad_checksum = {"isbn": "9781492056356", "title": "T", "author": "A", "pages": 1}
    assert client.post("/books", json=bad_checksum).status_code == 422
    assert client.post("/books", json={"isbn": "1"}).status_code == 422
    assert client.get("/books/not-an-isbn-at-all").status_code == 422


def test_status_update_delete_and_stats(client: TestClient) -> None:
    isbn = "9781491946008"
    res = client.put(f"/books/{isbn}/status", json={"status": "reading"})
    assert res.json()["status"] == "reading"
    assert client.delete(f"/books/{isbn}").status_code == 204
    assert client.get(f"/books/{isbn}").status_code == 404
    assert client.get("/stats").json()["books"] == 2
