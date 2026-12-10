from datetime import datetime
from pathlib import Path

from recipe_converter.model import ParsedItem


def _write(path: Path, reason: str, raw: str) -> None:
    ts = datetime.now().isoformat(timespec="seconds")
    with path.open("a") as f:
        f.write(f"{ts}\t{reason}\t{raw}\n")


def log_failures(items: list[ParsedItem], path: Path) -> None:
    for item in items:
        if item.amount is None:
            _write(path, "amount_none", item.raw)
        if item.text == "":
            _write(path, "empty_text", item.raw)


def log_manual(item: ParsedItem, path: Path) -> None:
    _write(path, "manual_entry", item.raw)
