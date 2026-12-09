from pathlib import Path

from recipe_converter.constants import load_pairs
from recipe_converter.model import ParsedItem


def add_ingredient(
        item: ParsedItem, key: str, variant: str, path: Path
        ) -> tuple[ParsedItem,str]:

    clean_key = key.strip().upper()
    clean_variant = variant.strip().lower()
    if not clean_key or not clean_variant:
        return item, "invalid input: key and variant must be non-empty"
    if " " in clean_key:
        return item, f"invalid key '{clean_key}': keys cannot contain spaces, replace with '_'"

    mappings = load_pairs(path)

    for existing_key, variants in mappings.items():
        if clean_variant in variants and existing_key != clean_key:
            return item, f"'{clean_variant}' already mapped to {existing_key}"

    if clean_key in mappings:
        if clean_variant in mappings[clean_key]:
            item.ingredient = clean_key
            return item, f"'{clean_variant}' already mapped to {clean_key}"
        mappings[clean_key].append(clean_variant)
        message = f"added '{clean_variant}' to {clean_key}"
    else:
        mappings[clean_key] = [clean_variant]
        message = f"created {clean_key} with variant '{clean_variant}'"

    lines = [f"{k}={','.join(vs)}" for k, vs in mappings.items()]
    try:
        path.write_text("\n".join(lines) + "\n")
    except OSError as e:
        return item, f"write failed: {e}"

    item.ingredient = clean_key
    return item, message
