import sys

import pytest

sys.path.append("/src/")

from src.app import discount


def test_discount():
    assert discount(100, 10) == 90.0
    assert discount(200, 25) == 150.0
    assert discount(50, 0) == 50.0
    assert discount(75, 100) == 0.0

def test_discount_invalid_percentage():
    with pytest.raises(SystemExit):
        discount(100, -10)  # negative discount percentage
    with pytest.raises(SystemExit):
        discount(100, 110)  # discount percentage greater than 100