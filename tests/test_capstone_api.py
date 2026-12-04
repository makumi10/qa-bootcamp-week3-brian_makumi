import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}

def test_adds_requested_product_and_quantity(cart):
    products_response = requests.get(
        f"{BASE_URL}/products",
        headers=HEADERS,
        timeout=10,
    )
    assert products_response.status_code == 200
    products = products_response.json()["data"]
    product = next(item for item in products if item.get("in_stock"))
    product_id = product["id"]
    quantity = 2

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers={**HEADERS, "Content-Type": "application/json"},
        json={"product_id": product_id, "quantity": quantity},
        timeout=10,
    )
    assert add_response.status_code == 200

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )
    assert cart_response.status_code == 200
    cart_items = cart_response.json()["cart_items"]
    matching_items = [item for item in cart_items if item["product_id"] == product_id]
    assert matching_items, f"Product {product_id} was not present in the cart"
    assert matching_items[0]["quantity"] == quantity

def test_rejects_add_without_quantity(cart):
    products_response = requests.get(
        f"{BASE_URL}/products",
        headers=HEADERS,
        timeout=10,
    )
    assert products_response.status_code == 200
    products = products_response.json()["data"]
    product = next(item for item in products if item.get("in_stock"))

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers={**HEADERS, "Content-Type": "application/json"},
        json={"product_id": product["id"]},
        timeout=10,
    )
    assert add_response.status_code == 422
    assert "quantity" in add_response.text.lower()