from src.book import Book
from src.bookcollection import BookCollection
from src.indexdict import IndexDict
from src.library import Library


def main() -> None:
    book1 = Book("DND", "ME", 2025, "guide", "ABC")
    book2 = Book("AKACHI", "YOU", 2007, "guide", "CBA")
    books = [book1, book2]
    need = BookCollection(books)
    print([book.title for book in need.books])
    index = IndexDict(books)
    print(index.dict_title)
    lib = Library(books)
    book3 = Book("insanity", "NOONE", 0, "zero", "NONE")
    need.add_to_coll(book3)
    print([book.title for book in need.books])
    print([book.title for book in lib.bookcollection.books])
    print(lib.indexdict.dict_title)
    lib.add(book3)
    print([book.title for book in lib.bookcollection.books])
    print(lib.indexdict.dict_title)



if __name__ == "__main__":
    main()
