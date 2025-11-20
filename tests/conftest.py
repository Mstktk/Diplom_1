import pytest
from unittest.mock import MagicMock

from tests.helpers import make_ingredient_mock


# ---------- КОНСТАНТЫ ЦЕН ----------
# Все цены в одном месте для прозрачности и удобства изменения
BUN_PRICE = 200.0
SAUCE_PRICE = 50.0
FILLING_PRICE = 150.0


# ---------- ФИКСТУРЫ ----------

@pytest.fixture
def bun_mock():
    """
    Мок булки со стабильным именем и ценой.
    Burger использует только get_name и get_price.
    """
    bun = MagicMock()
    bun.get_name.return_value = "white bun"
    bun.get_price.return_value = BUN_PRICE
    return bun


@pytest.fixture
def two_ingredients():
    """
    Два ингредиента: соус и начинка.
    """
    sauce = make_ingredient_mock("SAUCE", "ketchup", SAUCE_PRICE)
    filling = make_ingredient_mock("FILLING", "cutlet", FILLING_PRICE)
    return [sauce, filling]

