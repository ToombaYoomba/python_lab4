import pytest
from contextlib import nullcontext as does_not_raise
from src.book import Book
from src.bookcollection import BookCollection


@pytest.mark.parametrize(
    "test_id, initial_books, expected_len, expectation",
    [
        (1, [Book("Book1", "Author1", 2000, "Genre1", "ISBN1"), Book("Book2", "Author2", 2001, "Genre2", "ISBN2")], 2, does_not_raise()),
        (2, [], 0, does_not_raise()),
        (3, [Book("Test", "Author", 1999, "Test", "TEST")], 1, does_not_raise()),
        (4, [Book("Keep", "Author2", 2021, "Genre2", "ISBN2")], 1, does_not_raise()),
        (5, [], 1, does_not_raise()),
    ]
)
def test_bookcollection(test_id, initial_books, expected_len, expectation):
    with expectation:
        collection = BookCollection(initial_books)
        
        if test_id == 4:
            # тест удаления
            book_to_remove = Book("ToRemove", "Author", 2020, "Genre", "ISBN")
            collection.add_to_coll(book_to_remove)
            collection.rem_from_coll(book_to_remove)
            assert len(collection) == expected_len
            
        elif test_id == 5:
            # тест добавления
            new_book = Book("NewBook", "NewAuthor", 2023, "NewGenre", "NEWISBN")
            collection.add_to_coll(new_book)
            assert len(collection) == expected_len
            assert collection.books[0].title == "NewBook"
            
        else:
            assert len(collection) == expected_len
            assert len(collection.books) == expected_len


@pytest.mark.parametrize(
    "test_id, initial_books, key, expected_result, expectation",
    [
        (1, [Book("Book1", "A1", 2000, "G1", "I1"), Book("Book2", "A2", 2001, "G2", "I2")], 0, Book("Book1", "A1", 2000, "G1", "I1"), does_not_raise()),
        (2, [Book("Book1", "A1", 2000, "G1", "I1")], slice(0, 1), [Book("Book1", "A1", 2000, "G1", "I1")], does_not_raise()),
    ]
)
def test_bookcollection_getitem(test_id, initial_books, key, expected_result, expectation):
    with expectation:
        collection = BookCollection(initial_books)
        result = collection[key]
        
        if test_id == 1:
            # тест индекса
            assert result.title == expected_result.title
            assert result.author == expected_result.author
        elif test_id == 2:
            # тест среза
            assert len(result) == len(expected_result)
            assert result[0].title == expected_result[0].title


@pytest.mark.parametrize(
    "initial_books, del_book, expectation",
    [
        ([Book("Book1", "Author1", 2000, "Genre1", "ISBN1"), Book("Book2", "Author2", 2001, "Genre2", "ISBN2")], Book("B", "A", 2001, "G", "I"), pytest.raises(ValueError)),
    ]
)
def test_deletion(initial_books, del_book, expectation):
    with expectation:
        BookCollection(initial_books).rem_from_coll(del_book)
        assert 1 == 1