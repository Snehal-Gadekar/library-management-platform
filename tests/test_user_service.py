import pytest

from app.services.library_service import LibraryService


def test_add_user():
    LibraryService.add_user(
        "U201", "Test Student", "student@example.com", "Student"
    )

    user = LibraryService.get_user("U201")

    assert user is not None
    assert user["name"] == "Test Student"
    assert user["role"] == "Student"


def test_duplicate_user():
    LibraryService.add_user(
        "U201", "Test Student", "student@example.com", "Student"
    )

    with pytest.raises(ValueError):
        LibraryService.add_user(
            "U201", "Another Student", "another@example.com", "Student"
        )


def test_missing_user_details():
    with pytest.raises(ValueError):
        LibraryService.add_user(
            "", "Test Student", "student@example.com", "Student"
        )
