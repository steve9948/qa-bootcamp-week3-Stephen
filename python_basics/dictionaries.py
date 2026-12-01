user = {
    "username": "steve",
    "role": "qa_engineer",
    "active": True,
}

print("Username:", user["username"])

# .get() avoids KeyError when a key might not exist and supports a default value
print("Theme (.get default):", user.get("theme", "dark"))
print("Missing key (.get None):", user.get("email"))

# Add / update values
user["email"] = "steve@example.com"
user["active"] = False

for key, value in user.items():
    print(f"  {key}: {value}")