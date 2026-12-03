from profile_validator import is_notified


def test_notifications_set_to_true():
    user = {"id": 1, "username": "brian", "settings": {"notifications": True}}
    assert is_notified(user) is True


def test_no_settings():
    user = {"id": 2, "username": "jackline"}
    assert is_notified(user) is False


def test_settings_without_notifications():
    user = {"id": 3, "username": "sarah", "settings": {}}
    assert is_notified(user) is False


def test_notifications_set_to_false():
    user = {"id": 4, "username": "amina", "settings": {"notifications": False}}
    assert is_notified(user) is False