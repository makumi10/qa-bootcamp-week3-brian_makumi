import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        ({"id": 1, "username": "brian", "settings": {"notifications": True}}, True),
        ({"id": 2, "username": "jackline"}, False),
        ({"id": 3, "username": "sarah", "settings": {}}, False),
        ({"id": 4, "username": "amina", "settings": {"notifications": False}}, False),
    ],
    ids=[
        "notifications_true",
        "no_settings",
        "settings_without_notifications",
        "notifications_false",
    ],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected