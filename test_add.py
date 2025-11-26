# test_addition.py

from add import addition

def test_positive_numbers():
    assert addition(2, 3) == 5

def test_negative_numbers():
    assert addition(-1, -4) == -5

def test_mixed_numbers():
    assert addition(-1, 1) == 0
