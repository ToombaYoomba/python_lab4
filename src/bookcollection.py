from src.book import Book


class BookCollection:
    """
    Класс коллекции книг

    Имеет в себе список классовых объектов книг
    Имеет магический метод __getitem__ для доступа по индеĸсу / ĸлючу
    Имеет магический метод __len__ для вывода числа книг
    Имеет магический метод __iter__ для итерируемости класса
    Иммет функции для добавления и удаления книги из коллекции
    """
    def __init__(self, books: list[Book] = []):
        self.books = books

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.books[key]
        elif isinstance(key, slice):
            return self.books[key]
        else:
            raise TypeError(f"Invalid key type: {type(key)}")
        
    def __iter__(self):
        return iter(self.books)

    def __len__(self):
        return len(self.books)

    def add_to_coll(self, book):
        self.books.append(book)

    def rem_from_coll(self, book):
        if book in self.books:
            self.books.remove(book)
        else:
            raise ValueError(f"Книга {str(book)} не найдена в коллекции")
