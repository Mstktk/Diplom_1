from unittest.mock import MagicMock

from praktikum.ingredient import Ingredient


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

