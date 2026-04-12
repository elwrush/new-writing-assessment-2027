"""Demo tests for the add function - TDD demonstration."""
import pytest

from src.demo.math_utils import add


def test_add_returns_sum_of_two_numbers():
    """Test that add returns the correct sum."""
    result = add(2, 3)
    assert result == 5


def test_add_with_zero():
    """Test that add works with zero."""
    result = add(0, 5)
    assert result == 5


def test_add_with_negative_numbers():
    """Test that add works with negative numbers."""
    result = add(-1, -1)
    assert result == -2