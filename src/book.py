class Book():
    def __init__(self, title: str = None, author: str = None, year: int = None, genre: str = None, isbn: str = None):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __str__(self):
        return f"Book('{self.title}', '{self.author}', {self.year}, '{self.genre}', '{self.isbn}')"


