import pytest

from praktikum.burger import Burger
from tests.conftest import BUN_PRICE, SAUCE_PRICE, FILLING_PRICE
from tests.helpers import make_ingredient_mock


# ---------- ТЕСТЫ ПОВЕДЕНИЯ ----------

def test_set_buns_and_base_price(bun_mock):
    """
    Проверяем, что установка булки влияет на базовую цену.
    Цена = цена булки * 2 (верх + низ).
    """
    burger = Burger()
    burger.set_buns(bun_mock)
    expected_price = BUN_PRICE * 2
    assert burger.get_price() == expected_price


@pytest.mark.parametrize(
    "prices",
    [
        ([]),                      # без ингредиентов
        ([50.0]),                  # один ингредиент
        ([50.0, 75.0, 125.0]),     # несколько ингредиентов
    ],
)
def test_get_price_with_ingredients(bun_mock, prices):
    """
    Параметризованный тест цены:
    суммируем цену всех ингредиентов + двойная цена булки.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    for i, p in enumerate(prices, start=1):
        ing = make_ingredient_mock("FILLING", f"item{i}", p)
        burger.add_ingredient(ing)

    expected_total = BUN_PRICE * 2 + sum(prices)
    assert burger.get_price() == expected_total


def test_add_ingredient(two_ingredients, bun_mock):
    """
    Проверяем добавление ингредиентов.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    sauce, filling = two_ingredients
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)
    assert burger.ingredients == [sauce, filling]


def test_move_ingredient(two_ingredients, bun_mock):
    """
    Проверяем перемещение ингредиентов.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    sauce, filling = two_ingredients
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)
    burger.move_ingredient(1, 0)
    assert burger.ingredients == [filling, sauce]


def test_remove_ingredient(two_ingredients, bun_mock):
    """
    Проверяем удаление ингредиентов.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    sauce, filling = two_ingredients
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)
    burger.remove_ingredient(1)
    assert burger.ingredients == [sauce]


def test_get_receipt_exact_string(two_ingredients, bun_mock):
    """
    Проверяем финальную строку чека целиком.
    В исходном коде после второй строки с булкой добавлен '\\n',
    поэтому перед 'Price:' ДОЛЖНА быть пустая строка.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    for ing in two_ingredients:
        burger.add_ingredient(ing)

    expected_price = BUN_PRICE * 2 + SAUCE_PRICE + FILLING_PRICE
    expected_receipt = "\n".join(
        [
            "(==== white bun ====)",
            "= sauce ketchup =",
            "= filling cutlet =",
            "(==== white bun ====)\n",  # намеренный \n в конце строки
            f"Price: {expected_price}",
        ]
    )

    actual_receipt = burger.get_receipt()
    assert actual_receipt == expected_receipt
