import pytest
import random
from src.run_simulation import run_simulation


@pytest.mark.parametrize(
    "seed, expected_len",
    [
        (42, 6),
        (123, 23),
        (999, 44),
    ]
)
def test_run_simulation(seed, expected_len):
    result_lib = run_simulation(steps=5, seed=seed)

    assert len(result_lib) == expected_len

    result_lib2 = run_simulation(steps=5, seed=seed)
    assert len(result_lib) == len(result_lib2)