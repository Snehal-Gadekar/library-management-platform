import pytest

from app.services.library_service import LibraryService


def test_add_book():
    LibraryService.add_book(
        "B201", "Docker Fundamentals",
        "Test Author", "9781234567897", 4
    )

    book = LibraryService.get_book("B201")

    assert book is not None
    assert book["title"] == "Docker Fundamentals"
    assert book["total_copies"] == 4
    assert book["available_copies"] == 4


def test_duplicate_book():
    LibraryService.add_book(
        "B201", "Docker Fundamentals",
        "Test Author", "9781234567897", 4
    )

    with pytest.raises(ValueError):
        LibraryService.add_book(
            "B201", "Another Book",
            "Test Author", "9781234567897", 2
        )


def test_invalid_book_copies():
    with pytest.raises(ValueError):
        LibraryService.add_book(
            "B202", "Python Basics",
            "Test Author", "9781234567897", 0
        )


def test_search_books():
    LibraryService.add_book(
        "B201", "Docker Fundamentals",
        "Test Author", "9781234567897", 4
    )

    results = LibraryService.search_books("docker")

    assert any(
        book["title"] == "Docker Fundamentals"
        for book in results
    )


def test_book_not_found():
    assert LibraryService.get_book("B999") is None
