import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}


def _first_product_id() -> str:
    res = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    res.raise_for_status()
    items = res.json().get("data", [])
    assert items, "Expected at least one product in /products response"
    return items[0]["id"]


def test_add_product_to_cart(cart):
    product_id = _first_product_id()
    print(f"Created cart_id: {cart}")

    add_res = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 2},
        headers=HEADERS,
        timeout=10,
    )
    assert add_res.status_code in (200, 201), f"Unexpected add status: {add_res.status_code} {add_res.text}"

    get_res = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )
    assert get_res.status_code == 200
    body = get_res.json()

    cart_items = body.get("cart_items") or body.get("data", {}).get("cart_items") or []
    product_ids = [
        item.get("product_id") or item.get("product", {}).get("id")
        for item in cart_items
    ]
    assert product_id in product_ids


def test_missing_quantity_returns_422(cart):
    product_id = _first_product_id()
    print(f"Created cart_id: {cart}")

    res = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        headers=HEADERS,
        timeout=10,
    )
    assert res.status_code == 422
    assert "quantity" in res.text.lower()