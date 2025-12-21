from src.book import Book
from src.bookcollection import BookCollection
from src.indexdict import IndexDict

class Library():
    """
    Класс библиотеки

    Имеет в себе коллекцию книг и словарную ĸоллеĸцию
    Имеет метод поиска книги по её параметрам, который использует словарную коллекцию
    При добавлении или удалении книги меняется и коллекция книг и словарная коллекция
    Имеет магический метод __repr__ для вывода содержимого библиотеки
    Имеет магический метод __len__ для вывода числа книг
    """
    def __init__(self, books: list[Book] = []):
        self.bookcollection: BookCollection = BookCollection(books)
        self.indexdict: IndexDict = IndexDict(books)

    def search(self, title: str | None = None, author: str | None = None, year: int | None = None, genre: str | None = None, isbn: str | None = None):
        suitable: list[Book] = self.bookcollection.books

        if isbn is not None:
            suitable_isbn = [book for book in self.indexdict.dict_isbn[isbn]]
            suitable = set(suitable).intersection(suitable_isbn)

        if title is not None:
            suitable_title = [book for book in self.indexdict.dict_title[title]]
            suitable = set(suitable).intersection(suitable_title)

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

    def __repr__(self):
        books_to_print = []
        for book in self.bookcollection:
            books_to_print.append(str(book))

        if not books_to_print:
            return "Library(empty)"
        
        books_str = ",\n    ".join(books_to_print)

        return f"Library([\n    {books_str}\n])"
    
    def __len__(self):
        return len(self.bookcollection)