from src.library import Library
from src.step import step
import random


def run_simulation(steps: int = 20, seed: int | None = None):
    if seed is not None:
        random.seed(seed)
    lib = Library()
    for i in range(10):
        lib = step(lib, key=1, prt=False, seed=seed)

    print("-----------НАЧАЛО РАБОТЫ-----------")
    print("начальная библиотека:")
    print(lib)

    for i in range(steps):
        print(f"--------------------------------------шаг{i + 1}")
        lib = step(lib, seed=seed)
        print(f"\n{lib}")
    print("--------------------------------------")
    print("конечная библиотека:")
    print(lib)

    return lib
