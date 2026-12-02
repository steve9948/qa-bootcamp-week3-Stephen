# A function is a block of code that can be reused multiple times. Functions can take inputs (parameters) and return outputs (return values).
def calculate_line_total(unit_price: float, quantity: int = 1) -> float:
    return round(unit_price * quantity, 2)

# Formats a summary of an order line item.
def format_order_summary(item_name: str, total: float) -> str:
    return f"{item_name} -> Total: ${total:.2f}"

# Example usage of the functions
single_total = calculate_line_total(38.95)
bulk_total = calculate_line_total(38.95, 3)

print(format_order_summary("Combination Pliers", single_total))
print(format_order_summary("Combination Pliers (x3)", bulk_total))