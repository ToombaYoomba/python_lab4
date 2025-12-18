from src.book import Book
from src.bookcollection import BookCollection
from src.indexdict import IndexDict

class Library():
    def __init__(self, books: list[Book] = []):
        self.bookcollection: BookCollection = BookCollection(books)
        self.indexdict: IndexDict = IndexDict(books)

    def search(self, title: str = None, author: str = None, year: int = None, genre: str = None, isbn: str = None):
        suitable: list[Book] = self.bookcollection.books

        if isbn is not None:
            suitable = [self.indexdict.dict_isbn[isbn]]
            return suitable

        if title is not None:
            suitable = [self.indexdict.dict_title[title]]
            return suitable

        if author is not None:
            suitable_author = [book for book in self.indexdict.dict_author[author]]
            suitable = set(suitable).intersection(suitable_author)

        if year is not None:
            suitable_year = [book for book in self.indexdict.dict_year[year]]
            suitable = set(suitable).intersection(suitable_year)

        if genre is not None:
            suitable_genre = [book for book in self.indexdict.dict_genre[genre]]
            suitable = set(suitable).intersection(suitable_genre)

        return suitable
    
    def add(self, book: Book):
        self.bookcollection.add_to_coll(book)
        self.indexdict.add_to_dict(book)

    def rem(self, book: Book):
        self.bookcollection.rem_from_coll(book)
        self.indexdict.remove_from_dict(book)
        
        
