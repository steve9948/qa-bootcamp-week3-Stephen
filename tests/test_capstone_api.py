import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}


def _first_product_id() -> str:
    res = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    res.raise_for_status()
    items = res.json().get("data", [])
    assert items, "Expected at least one product in /products response"
    return items[0]["id"]


def test_capstone_api_add_valid_item_updates_cart(cart):
    """Happy path: adding a valid product to an isolated cart succeeds and persists in cart_items."""
    product_id = _first_product_id()
    add_res = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 2},
        headers=HEADERS,
        timeout=10,
    )
    assert add_res.status_code in (200, 201), (
        f"Expected 200/201 adding valid item, got {add_res.status_code}: {add_res.text}"
    )

    get_res = requests.get(f"{BASE_URL}/carts/{cart}", headers=HEADERS, timeout=10)
    assert get_res.status_code == 200
    body = get_res.json()
    cart_items = body.get("cart_items") or body.get("data", {}).get("cart_items") or []
    assert any(
        (item.get("product_id") or item.get("product", {}).get("id")) == product_id
        and item.get("quantity") == 2
        for item in cart_items
    ), f"Expected product {product_id} with quantity 2 in cart: {body}"


@pytest.mark.parametrize("invalid_quantity", [0, -1])
def test_capstone_api_reject_non_positive_quantity(cart, invalid_quantity):
    """Boundary risk: zero or negative item quantities must be rejected with 400 or 422."""
    product_id = _first_product_id()
    add_res = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": invalid_quantity},
        headers=HEADERS,
        timeout=10,
    )
    assert add_res.status_code in (400, 422), (
        f"Expected 400/422 for quantity={invalid_quantity}, got {add_res.status_code}: {add_res.text}"
    )