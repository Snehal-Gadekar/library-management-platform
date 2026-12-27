import pytest

from app.services.library_service import LibraryService


def test_borrow_book():
    before = LibraryService.get_book("B001")["available_copies"]

    LibraryService.borrow_book("U101", "B001")

    book = LibraryService.get_book("B001")

    assert book["available_copies"] == before - 1


def test_return_book():
    before = LibraryService.get_book("B001")["available_copies"]

    LibraryService.borrow_book("U101", "B001")
    LibraryService.return_book("U101", "B001")

    book = LibraryService.get_book("B001")

    assert book["available_copies"] == before


def test_student_borrow_limit():
    for _ in range(3):
        LibraryService.borrow_book("U101", "B001")

    with pytest.raises(ValueError):
        LibraryService.borrow_book("U101", "B001")


def test_borrow_invalid_user():
    with pytest.raises(ValueError):
        LibraryService.borrow_book("U999", "B001")


def test_borrow_invalid_book():
    with pytest.raises(ValueError):
        LibraryService.borrow_book("U101", "B999")


def test_return_without_active_loan():
    with pytest.raises(ValueError):
        LibraryService.return_book("U101", "B001")


def test_delete_user_with_active_loan():
    LibraryService.borrow_book("U101", "B001")

    with pytest.raises(ValueError):
        LibraryService.delete_user("U101")
