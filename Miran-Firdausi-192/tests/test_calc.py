import pytest

from calc import add, subtract, multiply, divide, power, mod


def test_add_two_numbers():
    assert add(1, 2) == 3


def test_add_multiple_numbers():
    assert add(1, 2, 3, 4) == 10


def test_add_no_args_raises():
    with pytest.raises(ValueError):
        add()


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(2, 3, 4) == 24


def test_multiply_no_args_raises():
    with pytest.raises(ValueError):
        multiply()


def test_divide():
    assert divide(9, 3) == 3


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_power():
    assert power(2, 5) == 32


def test_mod():
    assert mod(10, 3) == 1


def test_mod_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        mod(1, 0)
