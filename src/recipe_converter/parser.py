from recipe_converter.matching import match_ingredient
from recipe_converter.model import ParsedItem
from recipe_converter.unit import extract_unit, parse_amount


def tokenize(line: str) -> list[tuple[str, list[str]]]:
    groups: list[tuple[str, list[str]]] = []
    words: list[str] = []
    numbers: list[str] = []

    for token in line.split():
        if any(c.isdigit() for c in token):
            if words and numbers:
                groups.append((" ".join(numbers), words))
                words = []
                numbers = [token]
            else:
              numbers.append(token)
        elif token.strip():
            words.append(token.strip(",.;()"))
    if words or numbers:
        groups.append((" ".join(numbers), words))
    return groups

def parse_line(
        line: str,
        unit_variants: dict[str, list[str]],
        all_variants: list[str],
        variant_to_key: dict[str, str],
    ) -> list[ParsedItem]:
    items: list[ParsedItem] = []
    for amount_text, words in tokenize(line):
        amount = parse_amount(amount_text)
        unit, rest = extract_unit(words, unit_variants)
        text = " ".join(rest)
        item = ParsedItem(amount=amount, raw = line, text = text, unit=unit)
        item.ingredient = match_ingredient(text, all_variants, variant_to_key)
        items.append(item)

    for i in range(1,len(items)):
        if not items[i].ingredient and items[i-1].ingredient:
            items[i].ingredient = items[i-1].ingredient
            items[i].inherited_from = i-1

    return items

def parse_recipe(
        text_block: str,
        unit_variants: dict[str, list[str]],
        all_variants: list[str],
        variant_to_key: dict[str, str],
    ) -> list[ParsedItem]:
    items: list[ParsedItem] = []
    for line in text_block.splitlines():
        if line.strip():
            items.extend(parse_line(line, unit_variants, all_variants, variant_to_key))
    return items
