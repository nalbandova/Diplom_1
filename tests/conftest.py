from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE
from tests.data import BUN_NAME, BUN_PRICE, INGREDIENTS


@pytest.fixture
def bun_factory():
    def create(name=BUN_NAME, price=BUN_PRICE):
        bun = Mock(spec=Bun)
        bun.get_name.return_value = name
        bun.get_price.return_value = price
        return bun
    return create


@pytest.fixture
def ingredient_factory():
    def create(ingredient_type=INGREDIENT_TYPE_SAUCE, name='hot sauce', price=100):
        ingredient = Mock(spec=Ingredient)
        ingredient.get_type.return_value = ingredient_type
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        return ingredient
    return create


@pytest.fixture
def bun(bun_factory):
    return bun_factory()


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def burger_with_ingredients(burger, bun, ingredient_factory):
    burger.set_buns(bun)
    for ingredient_type, name, price in INGREDIENTS:
        burger.add_ingredient(ingredient_factory(ingredient_type, name, price))
    return burger
