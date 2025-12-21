from src.run_simulation import run_simulation

def main() -> None:
    try:
        steps = int(input("steps = "))
    except Exception:
        steps = 25

    try:
        seed = int(input("seed = "))
    except Exception:
        seed = None
        
    lib = run_simulation(steps, seed)


if __name__ == "__main__":
    main()