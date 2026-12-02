from typing import Optional

discount_code: Optional[str] = None

if discount_code is None:
    print("No discount code applied.")

discount_code = "QA10"

if discount_code is not None:
    print(f"Applied discount code: {discount_code}")