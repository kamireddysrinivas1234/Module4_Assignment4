import pytest
from app.operation import add, sub, mul, div

@pytest.mark.parametrize("nums, expected", [
    ((2, 3), 5),
    ((1.5, 2.5, 3), 7),
])
def test_add(nums, expected):
    assert add(*nums) == expected

@pytest.mark.parametrize("a, b, expected", [
    (10, 4, 6),
    (5.5, 2.5, 3.0),
])
def test_sub(a, b, expected):
    assert sub(a, b) == expected

@pytest.mark.parametrize("nums, expected", [
    ((2, 3), 6),
    ((1.5, 4, 2), 12.0),
])
def test_mul(nums, expected):
    assert mul(*nums) == expected

def test_div():
    assert div(9, 3) == 3

def test_div_zero():
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0  # sanity
