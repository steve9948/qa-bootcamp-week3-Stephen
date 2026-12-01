def is_notified(user: dict) -> bool:
    settings = user.get("settings") or {}
    notifications = settings.get("notifications")
    return notifications if isinstance(notifications, bool) else False


users = [
    {"id": 1, "username": "alice", "settings": {"notifications": True}},
    {"id": 2, "username": "Bob"},
    {"id": 3, "username": "Steve", "settings": {}},
]

for user in users:
    print(f"{user['username']}: {is_notified(user)}")