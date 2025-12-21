from src.library import Library
from src.step import step
import random


def run_simulation(steps: int = 20, seed: int | None = None) -> Library:
    """
    Симуляция определённого числа действий над библиотекой

    На вход получает библиотеку, число шагов симуляции и сид

    steps раз выполняет случайное действие над библиотекой 

    Возвращает изменённую библиотеку
    """
    if seed is not None:
        random.seed(seed)
    lib = Library()
    for i in range(10):
        lib = step(lib, key=1, prt=False)

    print("-----------НАЧАЛО РАБОТЫ-----------")
    print("начальная библиотека:")
    print(lib)

    for i in range(steps):
        print(f"--------------------------------------шаг{i + 1}")
        lib = step(lib)
        print(f"\n{lib}")
    print("--------------------------------------")
    print("конечная библиотека:")
    print(lib)

    return lib
