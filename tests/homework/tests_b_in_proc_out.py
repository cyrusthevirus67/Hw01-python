import pytest
from homework.b_in_proc_out.output import multiply_numbers

def test_multiply_integers():
    assert multiply_numbers(7, 7) == 49
    assert multiply_numbers(5, 5) == 25

def test_multiply_zero():
    assert multiply_numbers(0, 999) == 0

def test_multiply_negatives():
    assert multiply_numbers(-3, 4) == -12
    assert multiply_numbers(-3, -4) == 12

def test_multiply_floats():
    assert multiply_numbers(2.5, 0.4) == pytest.approx(1.0)
