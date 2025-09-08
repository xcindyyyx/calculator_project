# Importing the functions we want to test
from calculator import add, subtract, multiply, divide
import pytest

# Test the add function
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

# Test the subtract function
def test_subtract():
    assert subtract(5, 2) == 3
    assert subtract(0, 5) == -5

# Test the multiplication function
def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, -2) == 2

# Test the dividing function
def test_divide():
    assert divide(10, 2) == 5
    assert divide(12, 2) == 6
    with pytest.raises(ValueError):
        divide(20, 0)