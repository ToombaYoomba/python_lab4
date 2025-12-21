from src.book import Book


class BookCollection:
    def __init__(self, books: list[Book] = []):
        self.books = books

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.books[key]
        elif isinstance(key, slice):
            return self.books[key]
        else:
            raise TypeError(f"Invalid key type: {type(key)}")

    def __len__(self):
        return len(self.books)

    def add_to_coll(self, book):
        self.books.append(book)

    def rem_from_coll(self, book):
        if book in self.books:
            self.books.remove(book)
        else:
            raise ValueError(f"Книга {str(book)} не найдена в коллекции")
