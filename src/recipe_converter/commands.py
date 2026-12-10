import sys

from recipe_converter.config import INGREDIENT_SYNONYMS, PARSE_FAILURES
from recipe_converter.display import print_recipe
from recipe_converter.editor_ingredients import add_ingredient
from recipe_converter.failure_log import log_failures, log_manual
from recipe_converter.parser import parse_recipe
from recipe_converter.state import Session


def cmd_new(session: Session) -> None:
    print("Paste the recipe and press Ctrl+D when done:")
    session.items = parse_recipe(
            sys.stdin.read(),
            session.unit_variants,
            session.all_variants,
            session.variant_to_key,
            )
    log_failures(session.items, PARSE_FAILURES)
    print_recipe(session.items)


def cmd_edit(session: Session) -> None:
    if not session.items:
        print("No current recipe")
        return
    while True:
        raw = input("What line number do you want to edit (0 to finish): ").strip()
        try:
            choice = int(raw)
        except ValueError:
            print("Not a valid line number")
            continue
        if choice == 0:
            return
        if not 0 < choice <= len(session.items):
            print("Line number out of bounds")
            continue
        mode = input("l to log failed parse, d to edit density, i to edit ingredient: ").strip()
        if mode == "i":
            key = input("Input the ingredients canonical name: ")
            variant = input("Input name variant: ")
            session.items[choice-1], msg = add_ingredient(session.items[choice-1], key, variant, INGREDIENT_SYNONYMS)
            print(msg)
            print_recipe(session.items)
        elif mode == "d":
            print("not implemented")
        elif mode == "l":
            log_manual(session.items[choice-1], PARSE_FAILURES)
            print(f"logged line {choice} as parse failure")
        else:
            print("invalid mode")


def cmd_save(session: Session) -> None:
    if not session.items:
        print("no current recipe")
        return
    print("save not implemented")

def cmd_find(session: Session) -> None:
    print("find not implemented")

