def classify_stock(stock_count: int) -> str:
    if stock_count < 0:
        return "Invalid negative stock"
    elif stock_count == 0:
        return "Out of stock"
    elif stock_count < 5:
        return "Low stock"
    else:
        return "In stock"


for qty in [-1, 0, 3, 12]:
    print(f"Stock {qty}: {classify_stock(qty)}")