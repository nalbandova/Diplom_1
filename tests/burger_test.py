from unittest.mock import patch

import pytest

from praktikum.burger import Burger
from tests.data import (
    ADD_INGREDIENT_PARAMS,
    FULL_RECEIPT,
    GET_PRICE_PARAMS,
    GET_RECEIPT_PARAMS,
    MOVE_INGREDIENT_PARAMS,
    RECEIPT_TEMPLATE,
    REMOVE_INGREDIENT_PARAMS,
    SET_BUNS_PARAMS,
)


class TestBurger:

    @pytest.mark.parametrize('bun_price, expected_price', SET_BUNS_PARAMS)
    def test_set_buns_price_includes_two_buns(self, burger, bun_factory, bun_price, expected_price):
        burger.set_buns(bun_factory(price=bun_price))

        assert burger.get_price() == expected_price

    @pytest.mark.parametrize('ingredient_price, expected_price', ADD_INGREDIENT_PARAMS)
    def test_add_ingredient_adds_its_price(self, burger, bun, ingredient_factory, ingredient_price, expected_price):
        burger.set_buns(bun)

        burger.add_ingredient(ingredient_factory(price=ingredient_price))

        assert burger.get_price() == expected_price

    def test_add_ingredient_keeps_adding_order(self, burger_with_ingredients):
        assert burger_with_ingredients.get_receipt() == FULL_RECEIPT

    @pytest.mark.parametrize('index, expected_receipt', REMOVE_INGREDIENT_PARAMS)
    def test_remove_ingredient_removes_it_from_receipt(self, burger_with_ingredients, index, expected_receipt):
        burger_with_ingredients.remove_ingredient(index)

        assert burger_with_ingredients.get_receipt() == expected_receipt

    @pytest.mark.parametrize('index, new_index, expected_receipt', MOVE_INGREDIENT_PARAMS)
    def test_move_ingredient_changes_order_in_receipt(self, burger_with_ingredients, index, new_index,
                                                      expected_receipt):
        burger_with_ingredients.move_ingredient(index, new_index)

        assert burger_with_ingredients.get_receipt() == expected_receipt

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected_price', GET_PRICE_PARAMS)
    def test_get_price_returns_total_price(self, burger, bun_factory, ingredient_factory,
                                           bun_price, ingredient_prices, expected_price):
        burger.set_buns(bun_factory(price=bun_price))
        for price in ingredient_prices:
            burger.add_ingredient(ingredient_factory(price=price))

        assert burger.get_price() == expected_price

    def test_get_price_requests_bun_price_once(self, burger, bun):
        burger.set_buns(bun)

        burger.get_price()

        assert bun.get_price.call_count == 1

    @pytest.mark.parametrize('ingredient_type, name, expected_line', GET_RECEIPT_PARAMS)
    def test_get_receipt_returns_formatted_receipt(self, burger, bun, ingredient_factory,
                                                   ingredient_type, name, expected_line):
        burger.set_buns(bun)
        burger.add_ingredient(ingredient_factory(ingredient_type, name))

        with patch.object(Burger, 'get_price', return_value=300):
            receipt = burger.get_receipt()

        assert receipt == RECEIPT_TEMPLATE.format(line=expected_line)
        