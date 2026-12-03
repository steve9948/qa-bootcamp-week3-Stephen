import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {"id": 1, "username": "alice", "settings": {"notifications": True}},
            True,
        ),
        (
            {"id": 2, "username": "bob"},
            False,
        ),
        (
            {"id": 3, "username": "charlie", "settings": {}},
            False,
        ),
        (
            {"id": 4, "username": "dana", "settings": {"notifications": False}},
            False,
        ),
        (
            {"id": 5, "username": "evan", "settings": None},
            False,
        ),
        (
            {"id": 6, "username": "fiona", "settings": {"notifications": None}},
            False,
        ),
    ],
)
def test_is_notified(user: dict, expected: bool):
    assert is_notified(user) is expected