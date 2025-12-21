from contextlib import nullcontext as does_not_raise
import pytest

from src.book import Book


@pytest.mark.parametrize(
    "title, author, year, genre, isbn, expected_str, expectation",
    [
        ("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-389-12345-1", "Book('Война и мир', 'Лев Толстой', 1869, 'Роман', '978-5-389-12345-1')", does_not_raise()),
        (None, None, None, None, None, "Book('None', 'None', None, 'None', 'None')", does_not_raise()),
        ("", "", 0, "", "", "Book('', '', 0, '', '')", does_not_raise()),
    ]
)
def test_book(title, author, year, genre, isbn, expected_str, expectation):
    """Тестирование класса Book: создание и строковое представление"""
    with expectation:
        book = Book(title, author, year, genre, isbn)
        assert str(book) == expected_str
        assert book.title == title
        assert book.author == author
        assert book.year == year
        assert book.genre == genre
        assert book.isbn == isbn