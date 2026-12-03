import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_non_empty_catalogue():
    response = requests.get(
        f"{BASE_URL}/products",
        headers={"Accept": "application/json"},
        timeout=10,
    )

    assert response.status_code == 200

    payload = response.json()
    total = payload.get("total")
    assert isinstance(total, (int, float)) and not isinstance(total, bool)
    assert total > 0

    products = payload.get("data")
    assert isinstance(products, list) and len(products) > 0

    first_product = products[0]
    assert isinstance(first_product.get("name"), str) and first_product["name"].strip() != ""
    price = first_product.get("price")
    assert isinstance(price, (int, float)) and not isinstance(price, bool)
    assert price > 0