# Recipe Converter v.0.1.0.

Accepts a free-text recipe and parses them into structured line items.

## Description
- Reads a pasted recipe (most copy-pastes from websites work)
- Extracts amount and unit, and matches the ingredient against a canonical vocabulary using rapidFuzz.
- Displays the parsed recipe.
- User can correct mismatches by editing the vocabulary.

## Status
Currently implemented:
- Parsing
- Display
- Ingredient vocabulary editing

Coming up:
- Unit editing
- Density/volume conversion
- Save/load recipes

## Install

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run

```
recipe-converter
```

## Development

```
pytest
mypy src/
ruff check src/ tests/
```

## Layout

- `src/recipe_converter/` — package
- `data/` — canonical vocabularies (`ingredient_synonyms.txt`, `unit_variants.txt`)
- `tests/` — pytest tests
