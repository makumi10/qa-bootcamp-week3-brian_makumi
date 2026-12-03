import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


def get_product_id():
    response = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    return response.json()["data"][0]["id"]


def test_adding_a_product_works(cart):
    print("Cart id:", cart)
    product_id = get_product_id()

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 1},
        headers=HEADERS,
        timeout=10,
    )
    assert add_response.status_code == 200

    cart_response = requests.get(f"{BASE_URL}/carts/{cart}", headers=HEADERS, timeout=10)
    product_ids = [item["product_id"] for item in cart_response.json()["cart_items"]]
    assert product_id in product_ids


def test_missing_quantity_is_rejected(cart):
    print("Cart id:", cart)
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        headers=HEADERS,
        timeout=10,
    )

    assert response.status_code == 422
    assert "quantity" in response.text.lower()