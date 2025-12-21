import pytest
import random
from src.book import Book
from src.library import Library
from src.step import step


def test_step_all():
    random.seed(42)

    initial_book = Book("TestBook", "TestAuthor", 2020, "TestGenre", "TEST-ISBN-123")
    lib = Library([initial_book])

    empty_lib = Library()
    result_add = step(empty_lib, key=1, seed=42)
    assert len(result_add) == 55

    result_remove = step(lib, key=0, seed=42)
    assert len(result_remove) == 0

    lib = Library([initial_book])

    result_fire = step(lib, key=3, seed=42)
    assert len(result_fire) == 1

    result_bad_remove = step(lib, key=2, seed=42)
    assert len(result_bad_remove) == 1