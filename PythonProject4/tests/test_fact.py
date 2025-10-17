import pytest

from src.fact import fact


@pytest.mark.parametrize(
    "n, expected_result",
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 6),
        (4, 24),
        (5, 120),
        (6, 720),
        (7, 5040),
        (8, 40320),
        (9, 362880),
        (10, 3628800),
    ],
)
def test_fact_n_return_expect_result(n: int, expected_result: int):
    actual_result: int = fact(n)
    assert actual_result == expected_result