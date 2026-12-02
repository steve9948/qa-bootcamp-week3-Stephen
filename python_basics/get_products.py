import requests

URL = "https://api.practicesoftwaretesting.com/products"

response = requests.get(
    URL,
    timeout=10,
    headers={"Accept": "application/json"},
)
response.raise_for_status()

data = response.json()
total = data.get("total")
total = total if total is not None else 0

print("Status Code:", response.status_code)
print("Total Products:", total)