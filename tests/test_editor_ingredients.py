from pathlib import Path

from recipe_converter.editor_ingredients import add_ingredient
from recipe_converter.model import ParsedItem


def make_item(ingredient: str = "") -> ParsedItem:
    return ParsedItem(amount=1.0, raw="1 cup mystery", text="mystery", ingredient=ingredient)


def write_file(tmp_path: Path, content: str) -> Path:
    f = tmp_path / "synonyms.txt"
    f.write_text(content)
    return f


def test_new_key(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar\n")
    item = make_item()
    item, msg = add_ingredient(item, "HONEY", "honey", f)
    assert item.ingredient == "HONEY"
    assert "created" in msg
    assert "HONEY=honey" in f.read_text()


def test_add_variant_to_existing_key(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar\n")
    item = make_item()
    item, msg = add_ingredient(item, "SUGAR", "white sugar", f)
    assert item.ingredient == "SUGAR"
    assert "added" in msg
    assert "SUGAR=sugar,white sugar" in f.read_text()


def test_variant_already_under_this_key(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar\n")
    item = make_item()
    item, msg = add_ingredient(item, "SUGAR", "sugar", f)
    assert item.ingredient == "SUGAR"
    assert "already mapped" in msg


def test_variant_claimed_by_other_key(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar,table sugar\nSALT=salt\n")
    item = make_item(ingredient="SALT")
    original = item.ingredient
    item, msg = add_ingredient(item, "SUGAR", "salt", f)
    assert item.ingredient == original
    assert "already mapped to SALT" in msg
    assert "SUGAR=sugar,table sugar" in f.read_text()


def test_empty_input(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar\n")
    item = make_item()
    item, msg = add_ingredient(item, "", "honey", f)
    assert "invalid" in msg
    item, msg = add_ingredient(item, "HONEY", "", f)
    assert "invalid" in msg


def test_key_with_space(tmp_path: Path) -> None:
    f = write_file(tmp_path, "SUGAR=sugar\n")
    item = make_item()
    item, msg = add_ingredient(item, "NEW KEY", "x", f)
    assert "invalid" in msg
