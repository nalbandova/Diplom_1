from unittest.mock import Mock, patch

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


def create_bun_mock(name='black bun', price=100):
    bun = Mock(spec=Bun)
    bun.get_name.return_value = name
    bun.get_price.return_value = price
    return bun


def create_ingredient_mock(ingredient_type=INGREDIENT_TYPE_SAUCE, name='hot sauce', price=100):
    ingredient = Mock(spec=Ingredient)
    ingredient.get_type.return_value = ingredient_type
    ingredient.get_name.return_value = name
    ingredient.get_price.return_value = price
    return ingredient


class TestBurger:

    def test_new_burger_has_no_bun(self):
        burger = Burger()

        assert burger.bun is None

    def test_new_burger_has_no_ingredients(self):
        burger = Burger()

        assert burger.ingredients == []

    def test_set_buns_saves_bun(self):
        burger = Burger()
        bun = create_bun_mock()

        burger.set_buns(bun)

        assert burger.bun == bun

    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        ingredient = create_ingredient_mock()

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize('index, expected_order', [
        (0, [1, 2]),
        (1, [0, 2]),
        (2, [0, 1]),
    ])
    def test_remove_ingredient_deletes_by_index(self, index, expected_order):
        burger = Burger()
        ingredients = [create_ingredient_mock() for _ in range(3)]
        burger.ingredients = ingredients.copy()

        burger.remove_ingredient(index)

        assert burger.ingredients == [ingredients[i] for i in expected_order]

    @pytest.mark.parametrize('index, new_index, expected_order', [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (2, 1, [0, 2, 1]),
    ])
    def test_move_ingredient_changes_order(self, index, new_index, expected_order):
        burger = Burger()
        ingredients = [create_ingredient_mock() for _ in range(3)]
        burger.ingredients = ingredients.copy()

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [ingredients[i] for i in expected_order]

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected_price', [
        (100, [], 200),
        (200, [100], 500),
        (300, [100, 200, 300], 1200),
        (10.5, [0.25], 21.25),
    ])
    def test_get_price_returns_total_price(self, bun_price, ingredient_prices, expected_price):
        burger = Burger()
        burger.set_buns(create_bun_mock(price=bun_price))
        for price in ingredient_prices:
            burger.add_ingredient(create_ingredient_mock(price=price))

        assert burger.get_price() == expected_price

    @pytest.mark.parametrize('ingredient_type, name, expected_line', [
        (INGREDIENT_TYPE_SAUCE, 'hot sauce', '= sauce hot sauce ='),
        (INGREDIENT_TYPE_FILLING, 'cutlet', '= filling cutlet ='),
    ])
    def test_get_receipt_returns_formatted_receipt(self, ingredient_type, name, expected_line):
        burger = Burger()
        burger.set_buns(create_bun_mock(name='black bun'))
        burger.add_ingredient(create_ingredient_mock(ingredient_type=ingredient_type, name=name))
        expected_receipt = (
            '(==== black bun ====)\n'
            f'{expected_line}\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 300'
        )

        with patch.object(Burger, 'get_price', return_value=300):
            receipt = burger.get_receipt()

        assert receipt == expected_receipt
        