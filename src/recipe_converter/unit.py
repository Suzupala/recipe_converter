from fractions import Fraction

_UNICODE_FRACTIONS = {
    "½": "1/2",
    "⅓": "1/3",
    "⅔": "2/3",
    "¼": "1/4",
    "¾": "3/4",
    "⅕": "1/5",
    "⅖": "2/5",
    "⅗": "3/5",
    "⅘": "4/5",
    "⅙": "1/6",
    "⅚": "5/6",
    "⅛": "1/8",
    "⅜": "3/8",
    "⅝": "5/8",
    "⅞": "7/8",
}

def _normalize_fractions(s: str) -> str:
    for uni, ascii_frac in _UNICODE_FRACTIONS.items():
        s = s.replace(uni, " " + ascii_frac + " ")
    return s.strip()

def parse_amount(s: str) -> float | None:
    s = _normalize_fractions(s)
    if not s:
        return None
    total = 0.0
    try:
        for part in s.split():
            clean = part.strip(",.();")
            if not clean:
                continue
            if "/" in clean:
                total += float(Fraction(part))
            else:
                total += float(clean)
    except (ValueError, ZeroDivisionError):
        return None
    return total

def extract_unit(
        words: list[str], unit_variants: dict[str, list[str]]) -> tuple[str, list[str]]:
    for i, word in enumerate(words):
        clean = word.strip(",.;()")
        for canonical, variants in unit_variants.items():
            if clean in variants:
                return canonical, words[:i] + words [i +1:]
    return "", words

