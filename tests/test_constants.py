from pathlib import Path

from recipe_converter.constants import build_variant_index, load_pairs


def test_load_pairs_basic(tmp_path: Path) -> None:
    f = tmp_path / "ing.txt"
    f.write_text("SUGAR=sugar, white sugar\nFLOUR=flour,ap flour\n")
    result = load_pairs(f)
    assert result == {
            "SUGAR": ["sugar", "white sugar"],
            "FLOUR": ["flour", "ap flour"],
            }

def test_load_pairs_ignores_blank_and_invalid(tmp_path: Path) -> None:
    f = tmp_path / "ing.txt"
    f.write_text("\n\nSUGAR=sugar\nnot a line\n")
    assert load_pairs(f) == {"SUGAR": ["sugar"]}


def test_build_variant_index() -> None:
    ingredients = {"SUGAR": ["sugar", "white sugar"], "FLOUR": ["flour"]}
    all_v, v_to_k = build_variant_index(ingredients)
    assert set(all_v) == {"sugar", "white sugar", "flour"}
    assert v_to_k["white sugar"] == "SUGAR"
    assert v_to_k["flour"] == "FLOUR"
