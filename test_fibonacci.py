
from Fibonacci import Fibonacci
import pytest


def test_fibonacci_init_invalid():
    

    with pytest.raises(ValueError):
        Fibonacci(8.9)
        assert   expected_positions == {
            1: 0,
            2: 1,
            3: 1,
            4: 2,
            10: 34
        }
    with pytest.raises(ValueError):
        Fibonacci(-5)

    