import pytest

from praktikum.bun import Bun

BUN_TEST_DATA = [
    ("sesame bun", 150),
    ("brioche bun", 250.0),
    ("whole wheat bun", 0),
]


class TestBun:

    @pytest.mark.parametrize("name, price", BUN_TEST_DATA)
    def test_bun_returns_correct_price(self, name, price):
        bun = Bun(name, price)
        assert bun.get_price() == price

    @pytest.mark.parametrize("name, price", BUN_TEST_DATA)
    def test_bun_returns_correct_name(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name