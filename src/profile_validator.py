user_with_notifications = {
    "id": 1,
    "username": "brian",
    "settings": {"notifications": True},
}

user_without_settings = {
    "id": 2,
    "username": "jackline",
}

user_with_empty_settings = {
    "id": 3,
    "username": "sarah",
    "settings": {},
}


def is_notified(user):
    settings = user.get("settings") or {}
    notifications = settings.get("notifications")
    if notifications:
        return notifications
    return False


print(user_with_notifications["username"], is_notified(user_with_notifications))
print(user_without_settings["username"], is_notified(user_without_settings))
print(user_with_empty_settings["username"], is_notified(user_with_empty_settings))