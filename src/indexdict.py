from src.book import Book


class IndexDict:
    """
    Класс словарной ĸоллеĸции

    Имеет в себе словари классовых объектов книги, сортирующие книги по их параметрам
    При добавлении или удалении книги меняется каждый из словарей
    """
    def __init__(self, books: list[Book] = []):
        self.dict_isbn: dict[str, list[Book]] = {}
        isbns = tuple([book.isbn for book in books])
        for isbn in isbns:
            self.dict_isbn[isbn] = [book for book in books if book.isbn == isbn]

        self.dict_title: dict[str, list[Book]] = {}
        titles = tuple([book.title for book in books])
        for title in titles:
            self.dict_title[title] = [book for book in books if book.title == title]

        self.dict_author: dict[str, list[Book]] = {}
        authors = tuple([book.author for book in books])
        for author in authors:
            self.dict_author[author] = [book for book in books if book.author == author]

        self.dict_year: dict[int, list[Book]] = {}
        years = tuple([book.year for book in books])
        for year in years:
            self.dict_year[year] = [book for book in books if book.year == year]

        self.dict_genre: dict[int, list[Book]] = {}
        genres = tuple([book.genre for book in books])
        for genre in genres:
            self.dict_genre[genre] = [book for book in books if book.genre == genre]

    def add_to_dict(self, book: Book):
        if book.isbn in self.dict_isbn.keys():
            self.dict_isbn[book.isbn].append(book)
        else:
            self.dict_isbn[book.isbn] = [book]

        if book.title in self.dict_title.keys():
            self.dict_title[book.title].append(book)
        else:
            self.dict_title[book.title] = [book]

        if book.author in self.dict_author.keys():
            self.dict_author[book.author].append(book)
        else:
            self.dict_author[book.author] = [book]

        if book.year in self.dict_year.keys():
            self.dict_year[book.year].append(book)
        else:
            self.dict_year[book.year] = [book]

        if book.genre in self.dict_genre.keys():
            self.dict_genre[book.genre].append(book)
        else:
            self.dict_genre[book.genre] = [book]

    def remove_from_dict(self, book: Book):
        if book.isbn not in self.dict_isbn.keys():
            raise ValueError(f"Book {book} not in IndexDict isbn")
        self.dict_isbn[book.isbn].remove(book)
        if len(self.dict_isbn[book.isbn]) == 0:
            del self.dict_isbn[book.isbn]

        if book.title not in self.dict_title.keys():
            raise ValueError(f"Book {book} not in IndexDict titles")
        self.dict_title[book.title].remove(book)
        if len(self.dict_title[book.title]) == 0:
            del self.dict_title[book.title]

        self.dict_author[book.author].remove(book)
        if len(self.dict_author[book.author]) == 0:
            del self.dict_author[book.author]

        self.dict_year[book.year].remove(book)
        if len(self.dict_year[book.year]) == 0:
            del self.dict_year[book.year]

        self.dict_genre[book.genre].remove(book)
        if len(self.dict_genre[book.genre]) == 0:
            del self.dict_genre[book.genre]