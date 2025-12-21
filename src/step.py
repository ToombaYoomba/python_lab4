from random import choice, randint
import random

from src.library import Library
from src.random_books import RANDOM_BAD_BOOKS, RANDOM_BOOKS


def step(library: Library, key: int | None = None, prt: bool = True, seed: int | None = None) -> Library:
    """
    Рандомное действие с классовым объектом библиотеки

    На вход получает библиотеку, ключ для выбора конкретного действия, 
    ключ для определения вывода print, 
    сид для конкретного сида работы

    Выполняет одно из 5 действий с библиотекой на основе ключа (или рандомно, если его нету)

    Возвращает изменённую библиотеку
    """
    if seed is not None:
        random.seed(seed)
    if key is None:
        key = randint(0, 4)
    comm = key
    # print(f"***************COM {comm}******************")

    if comm == 1:
        # добавить книгу из списка RANDOM_BOOKS
        rand_book = choice(RANDOM_BOOKS)
        library.add(rand_book)
        if prt:
            print(f"Добавлена книга {str(rand_book)}")
        return library

    elif comm == 0:
        # улалить книгу из билиотеки
        try:
            if len(library) == 0:
                raise ValueError("Пустая библиотека невозможно удалить рандомную книгу")
            rand_book = choice(library.bookcollection)
            library.rem(rand_book)
            if prt:
                print(f"Убрана книга {str(rand_book)}")
            return library
        except ValueError as Error:
            print(Error)
            return library

    elif comm == 2:
        # попытаться удалить несуществующую книгу из списка RANDOM_BAD_BOOKS
        try:
            rand_book = choice(RANDOM_BAD_BOOKS)
            library.rem(rand_book)
            return library
        except ValueError as error:
            print(error)
            return library

    elif comm == 3:
        # пожар. сжигает не более половины книг в библиотеке
        print("ПОЖАР В БИБЛИОТЕКЕ")
        # print(library)
        burn_books = []
        num = randint(0, int(len(library) / 2))
        for i in range(0, num):
            rand_book = choice(library.bookcollection)
            library.rem(rand_book)
            burn_books.append(rand_book)

        if num == 0:
            print("УСПЕХ! НИ ОДНА КНИГА НЕ СГОРЕЛА\n")
        else:
            print("\nСГОРЕВШИЕ КНИГИ:")
            for book in burn_books:
                print(f"      {str(book)},")
            print(f"\nВСЕГО КНИГ СГОРЕЛО: {num}\n")

        return library

    elif comm == 4:
        # поиск книги по параметрам автор/жанр/год. параметры рандомны, берутся из книг в библиотеке
        auth = None
        genr = None
        yr = None
        if randint(0, 1):
            auth = choice(list(library.indexdict.dict_author.keys()))

        if randint(0, 1):
            genr = choice(list(library.indexdict.dict_genre.keys()))

        if randint(0, 1):
            yr = choice(list(library.indexdict.dict_year.keys()))

        found = library.search(author=auth, genre=genr, year=yr)

        if len(found) != 0:
            print(
                f"Найденные книги по параметрам {f'| автор: {auth} |' if auth is not None else ''}{f'| жанр: {genr} |' if genr is not None else ''}{f'| год: {yr} |' if yr is not None else ''}"
            )
            for book in found:
                print(f"        {str(book)}")
        elif len(found) == len(library):
            print(
                "Не введены параметры поиска, так что подходят все книги в библиотеке!"
            )
        else:
            print(
                f"Не найдены книги с параметрами {f'| автор: {auth} |' if auth is not None else ''}{f'| жанр: {genr} |' if genr is not None else ''}{f'| год: {yr} |' if yr is not None else ''}"
            )

        return library
