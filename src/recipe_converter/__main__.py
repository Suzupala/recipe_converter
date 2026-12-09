from recipe_converter.commands import cmd_edit, cmd_find, cmd_new, cmd_save
from recipe_converter.config import INGREDIENT_SYNONYMS, UNIT_VARIANTS
from recipe_converter.constants import build_variant_index, load_pairs
from recipe_converter.state import Session


def main() -> None:
    ingredients = load_pairs(INGREDIENT_SYNONYMS)
    all_variants, variant_to_key = build_variant_index(ingredients)
    session = Session(
        unit_variants=load_pairs(UNIT_VARIANTS),
        all_variants=all_variants,
        variant_to_key=variant_to_key,
    )

    handlers = {
        "n": cmd_new,
        "e": cmd_edit,
        "s": cmd_save,
        "f": cmd_find,
    }

    while True:
        cmd = input("'f' find, 'n' new, 's' save, 'e' edit, 'q' quit: ").strip().lower()
        if cmd == "q":
            break
        handler = handlers.get(cmd)
        if handler is None:
            print("invalid command")
        else:
            handler(session)


if __name__ == "__main__":
    main()
