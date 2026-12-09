from recipe_converter.model import ParsedItem


def print_recipe(items: list[ParsedItem]) -> None:
    print("\n\n ---RECIPE--- \n")
    for i, item in enumerate(items, 1):
        amount = f"{item.amount:.2f}" if item.amount is not None else "NA"
        ingredient = item.ingredient or "(unmatched)"
        unit = item.unit or "-"
        print(f"{i}. {amount:<8} {unit:<12} {ingredient:<20} '{item.text}'")

