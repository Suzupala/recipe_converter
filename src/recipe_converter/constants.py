from pathlib import Path


def load_pairs(path: Path) -> dict[str,list[str]]:
    result: dict[str, list[str]] = {}
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or "=" not in line:
            continue
        key, vals = line.split("=", 1)
        result[key.strip()] = [v.strip() for v in vals.split(",") if v.strip()]
    return result

def build_variant_index(ingredients: dict[str, list[str]],) -> tuple[list[str], dict[str,str]]:
    all_variants: list[str] = []
    variant_to_key: dict[str,str] = {}
    for key, variants in ingredients.items():
        for v in variants:
            all_variants.append(v)
            variant_to_key[v] = key
    return all_variants, variant_to_key
