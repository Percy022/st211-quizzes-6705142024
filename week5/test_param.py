import pytest
from mathutils import is_even

@pytest.mark.parametrize("n", [2, 4, 6, 8, 100])
def test_even_numbers(n):
    assert is_even(n) == True

@pytest.mark.parametrize("n", [1, 3, 5, 7, 99])
def test_odd_numbers(n):
    assert is_even(n) == False

