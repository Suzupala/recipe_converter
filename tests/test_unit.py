from recipe_converter.unit import extract_unit, parse_amount


def test_parse_amount_whole() -> None:
    assert parse_amount("2") == 2.0


def test_parse_amount_fraction() -> None:
    assert parse_amount("3/4") == 0.75


def test_parse_amount_mixed() -> None:
    assert parse_amount("1 1/2") == 1.5

def test_parse_amount_decimal() -> None:
    assert parse_amount("16.5") == 16.5


def test_parse_amount_trailing_comma() -> None:
    assert parse_amount("1,") == 1.0


def test_parse_amount_paren() -> None:
    assert parse_amount("(16.5") == 16.5

def test_parse_amount_unicode() -> None:
    assert parse_amount("½") == 0.5
    assert parse_amount("1½") == 1.5


def test_parse_amount_invalid() -> None:
    assert parse_amount("garbage") is None
    assert parse_amount("") is None
    assert parse_amount("1/0") is None


def test_extract_unit_basic() -> None:
    units = {"CUP": ["cup", "cups"], "TEASPOON": ["tsp", "teaspoon"]}
    unit, rest = extract_unit(["cup", "flour"], units)
    assert unit == "CUP"
    assert rest == ["flour"]


def test_extract_unit_none() -> None:
    units = {"CUP": ["cup"]}
    unit, rest = extract_unit(["pumpkin", "puree"], units)
    assert unit == ""
    assert rest == ["pumpkin", "puree"]


def test_extract_unit_does_not_mutate() -> None:
    units = {"CUP": ["cup"]}
    words = ["cup", "flour"]
    extract_unit(words, units)
    assert words == ["cup", "flour"]
