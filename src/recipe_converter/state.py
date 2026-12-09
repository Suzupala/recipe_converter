from dataclasses import dataclass, field

from recipe_converter.model import ParsedItem


@dataclass
class Session:
    unit_variants: dict[str, list[str]]
    all_variants: list[str]
    variant_to_key: dict[str, str]
    items: list[ParsedItem] = field(default_factory=list)
