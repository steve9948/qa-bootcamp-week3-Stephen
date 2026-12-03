from pathlib import Path
import sqlite3

import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"


@pytest.fixture
def cart():
    response = requests.post(
        f"{BASE_URL}/carts",
        json={},
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()

    payload = response.json()
    cart_id = payload.get("id") or payload.get("data", {}).get("id")
    assert cart_id, f"Expected cart id in response: {payload}"

    try:
        yield cart_id
    finally:
        requests.delete(
            f"{BASE_URL}/carts/{cart_id}",
            headers=HEADERS,
            timeout=10,
        )


@pytest.fixture
def db():
    conn = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()