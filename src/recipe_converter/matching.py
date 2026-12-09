from rapidfuzz import fuzz, process


def match_ingredient(
        text: str,
        all_variants: list[str],
        variant_to_key: dict[str, str],
        threshold: int = 70,
        ) -> str:
    cleaned = text.strip(" ,;:.")
    if not cleaned:
        return ""
    best = process.extractOne(cleaned, all_variants, scorer=fuzz.token_set_ratio)
    if best is None or best[1] < threshold:
        return ""
    return variant_to_key[best[0]]
