import pytest
from unittest.mock import MagicMock

from praktikum.burger import Burger
from praktikum.ingredient import Ingredient  # только для spec у моков


# ---------- ФИКСТУРЫ ----------

@pytest.fixture
def bun_mock():
    """
    Мок булки со стабильным именем и ценой.
    Burger использует только get_name и get_price.
    """
    bun = MagicMock()
    bun.get_name.return_value = "white bun"
    bun.get_price.return_value = 200.0
    return bun


def make_ingredient_mock(ing_type: str, name: str, price: float):
    """
    Создаём мок ингредиента с интерфейсом Ingredient.
    spec=Ingredient гарантирует наличие нужных методов.
    """
    ing = MagicMock(spec=Ingredient)
    ing.get_type.return_value = ing_type
    ing.get_name.return_value = name
    ing.get_price.return_value = price
    return ing


@pytest.fixture
def two_ingredients():
    """
    Два ингредиента: соус и начинка.
    """
    sauce = make_ingredient_mock("SAUCE", "ketchup", 50.0)
    filling = make_ingredient_mock("FILLING", "cutlet", 150.0)
    return [sauce, filling]


# ---------- ТЕСТЫ ПОВЕДЕНИЯ ----------

def test_set_buns_and_base_price(bun_mock):
    """
    Проверяем, что установка булки влияет на базовую цену.
    Цена = цена булки * 2 (верх + низ).
    """
    burger = Burger()
    burger.set_buns(bun_mock)
    assert burger.get_price() == 200.0 * 2  # 400.0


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

    expected_total = 200.0 * 2 + sum(prices)
    assert burger.get_price() == expected_total


def test_add_remove_move_ingredient(two_ingredients, bun_mock):
    """
    Проверяем добавление, удаление и перемещение ингредиентов.
    """
    burger = Burger()
    burger.set_buns(bun_mock)

    sauce, filling = two_ingredients
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)
    assert burger.ingredients == [sauce, filling]

    burger.move_ingredient(1, 0)
    assert burger.ingredients == [filling, sauce]

    burger.remove_ingredient(1)
    assert burger.ingredients == [filling]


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

    expected_price = 200.0 * 2 + 50.0 + 150.0  # 500.0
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
