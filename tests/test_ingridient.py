import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

INGREDIENT_TEST_DATA = [
    (INGREDIENT_TYPE_SAUCE, "chili sauce", 50),
    (INGREDIENT_TYPE_SAUCE, "mayo", 150.0),
    (INGREDIENT_TYPE_FILLING, "beef patty", 300),
    (INGREDIENT_TYPE_FILLING, "mushroom", 0),
]


class TestIngredient:

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENT_TEST_DATA)
    def test_get_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENT_TEST_DATA)
    def test_get_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENT_TEST_DATA)
    def test_get_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price