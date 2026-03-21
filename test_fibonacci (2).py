from Fibonacci import Fibonacci
import pytest

def test_fibonacci_next_valid():
    fib = Fibonacci(5)
    assert next(fib) == 0
    assert next(fib) == 1
    assert next(fib) == 1
    assert next(fib) == 2
    assert next(fib) == 3
  