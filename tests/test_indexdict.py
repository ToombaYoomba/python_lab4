import pytest
from contextlib import nullcontext as does_not_raise
from src.book import Book
from src.indexdict import IndexDict


@pytest.mark.parametrize(
    "test_id, initial_books, expected_isbn_count, expectation",
    [
        (1, [], 0, does_not_raise()),
        (2, [Book("Book1", "A1", 2000, "G1", "ISBN1"), Book("Book2", "A2", 2001, "G2", "ISBN2")], 3, does_not_raise()),
        (3, [Book("Book1", "A1", 2000, "G1", "ISBN1")], 0, does_not_raise()),
    ]
)
def test_indexdict(test_id, initial_books, expected_isbn_count, expectation):
    with expectation:
        index = IndexDict(initial_books)
        
        if test_id == 1:
            assert len(index.dict_isbn) == expected_isbn_count
            assert len(index.dict_title) == expected_isbn_count
            assert len(index.dict_author) == expected_isbn_count
            assert len(index.dict_year) == expected_isbn_count
            assert len(index.dict_genre) == expected_isbn_count
            
        elif test_id == 2:
            assert len(index.dict_isbn) == 2
            assert len(index.dict_author) == 2
            
            new_book = Book("Book3", "A1", 2002, "G3", "ISBN3")
            index.add_to_dict(new_book)
            
            assert len(index.dict_isbn) == expected_isbn_count
            assert len(index.dict_author["A1"]) == 2
            
        elif test_id == 3:
            assert len(index.dict_isbn) == 1
            
            book_to_remove = initial_books[0]
            index.remove_from_dict(book_to_remove)
            
            assert len(index.dict_isbn) == expected_isbn_count
            assert len(index.dict_title) == 0
            assert len(index.dict_author) == 0