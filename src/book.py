class Book():
    """
    Класс книги

    Имеет в себе значения: название, автор, год, жанр, isbn
    Имеет магический метод __str__ для вывода содержимого
    """
    def __init__(self, title: str | None = None, author: str | None = None, year: int | None = None, genre: str | None = None, isbn: str | None = None):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __str__(self):
        return f"Book('{self.title}', '{self.author}', {self.year}, '{self.genre}', '{self.isbn}')"


