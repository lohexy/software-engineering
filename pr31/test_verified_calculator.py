import pytest
from discount_calculator import discount_calculator

def test_old_senior():
    calc = discount_calculator()
    assert calc.CalculateDiscount(100, 65) == 15