import pytest
from contextlib import nullcontext as does_not_raise
from src.book import Book
from src.library import Library


@pytest.mark.parametrize(
    "books, expected_str_part, expectation",
    [
        ([], "Library(empty)", does_not_raise()),
        ([Book("Book1", "A1", 2000, "G1", "I1")], "Book('Book1', 'A1', 2000, 'G1', 'I1')", does_not_raise()),
    ]
)
def test_library_repr(books, expected_str_part, expectation):
    with expectation:
        lib = Library(books)
        assert expected_str_part in str(lib)


@pytest.mark.parametrize(
    "test_id, initial_books, book_to_use, expected_len, expectation",
    [
        (1, [], Book("New", "Author", 2023, "Genre", "ISBN"), 1, does_not_raise()),
        (2, [Book("B1", "A1", 2000, "G1", "I1")], None, 0, does_not_raise()),
        (3, [Book("B1", "A1", 2000, "G1", "I1")], Book("Nonexistent", "X", 9999, "Y", "Z"), 1, pytest.raises(ValueError)),
    ]
)
def test_library_add_remove(test_id, initial_books, book_to_use, expected_len, expectation):
    with expectation:
        lib = Library(initial_books)
        
        if test_id == 1:
            lib.add(book_to_use)
            assert len(lib) == expected_len
        elif test_id == 2:
            book_to_remove = initial_books[0]
            lib.rem(book_to_remove)
            assert len(lib) == expected_len
        elif test_id == 3:
            lib.rem(book_to_use)


@pytest.mark.parametrize(
    "initial_books, search_params, expected_count, expectation",
    [
        ([Book("Book1", "Author1", 2000, "Genre1", "ISBN1")], {"isbn": "ISBN1"}, 1, does_not_raise()),
        ([Book("Book1", "Author1", 2000, "Genre1", "ISBN1"), Book("Book2", "Author1", 2001, "Genre2", "ISBN2")], {"author": "Author1"}, 2, does_not_raise()),
        ([Book("Book1", "Author1", 2000, "Genre1", "ISBN1"), Book("Book2", "Author2", 2000, "Genre2", "ISBN2")], {"year": 2000}, 2, does_not_raise()),
    ]
)
def test_library_search(initial_books, search_params, expected_count, expectation):
    with expectation:
        lib = Library(initial_books)
        result = lib.search(**search_params)
        assert len(result) == expected_count