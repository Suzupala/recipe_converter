from pathlib import Path

DATA_DIR = Path(__file__).parent.parent.parent / "data"

INGREDIENT_SYNONYMS = DATA_DIR / "ingredient_synonyms.txt"
UNIT_VARIANTS = DATA_DIR / "unit_variants.txt"
PARSE_FAILURES = DATA_DIR / "parse_failures.log"
