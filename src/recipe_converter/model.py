from dataclasses import dataclass


@dataclass
class ParsedItem:
    amount: float | None
    text: str
    unit: str = ""
    ingredient: str = ""
    inherited_from: int | None = None
