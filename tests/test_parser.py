from recipe_converter.constants import build_variant_index
from recipe_converter.parser import parse_line

INGREDIENTS = {
    "SUGAR": ["sugar", "white sugar"],
    "VANILLA": ["vanilla", "vanilla extract"],
    "FLOUR": ["flour", "plain flour"],
}
ALL_VARIANTS, VARIANT_TO_KEY = build_variant_index(INGREDIENTS)

UNITS = {"CUP": ["cup", "cups"], "TEASPOON": ["tsp", "teaspoon"]}


def test_simple_line() -> None:
    items = parse_line("1 cup sugar", UNITS, ALL_VARIANTS, VARIANT_TO_KEY)
    assert len(items) == 1
    assert items[0].amount == 1.0
    assert items[0].unit == "CUP"
    assert items[0].ingredient == "SUGAR"
    assert items[0].raw == "1 cup sugar"


def test_two_different_ingredients() -> None:
    items = parse_line("1 cup sugar + 1 tsp vanilla", UNITS, ALL_VARIANTS, VARIANT_TO_KEY)
    assert len(items) == 2
    assert items[0].ingredient == "SUGAR"
    assert items[1].ingredient == "VANILLA"


def test_inheritance() -> None:
    items = parse_line("1 cup sugar + 1 tsp for later", UNITS, ALL_VARIANTS, VARIANT_TO_KEY)
    assert len(items) == 2
    assert items[0].ingredient == "SUGAR"
    assert items[1].ingredient == "SUGAR"
    assert items[1].inherited_from == 0


def test_amount_only_and_unit() -> None:
    items = parse_line("1 cup", UNITS, ALL_VARIANTS, VARIANT_TO_KEY)
    assert len(items) == 1
    assert items[0].amount == 1.0
    assert items[0].unit == "CUP"
    assert items[0].text == ""
