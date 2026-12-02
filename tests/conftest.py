import sqlite3
from pathlib import Path

import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}
DB_PATH = Path(__file__).parent.parent / "data" / "shop.db"


@pytest.fixture
def cart():
    response = requests.post(f"{BASE_URL}/carts", headers=HEADERS, timeout=10)
    assert response.status_code == 201
    cart_id = response.json()["id"]

    yield cart_id

    requests.delete(f"{BASE_URL}/carts/{cart_id}", headers=HEADERS, timeout=10)


@pytest.fixture
def db():
    connection = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)

    yield connection

    connection.close()