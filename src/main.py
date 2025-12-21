from src.run_simulation import run_simulation

def main() -> None:
    steps = int(input("steps = "))
    seed = int(input("seed = "))
    lib = run_simulation(steps, seed)


if __name__ == "__main__":
    main()
