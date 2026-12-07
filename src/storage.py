import json
from pathlib import Path
from src.models import Contract

DATA_FILE = Path("data/contracts.json")


def load() -> list[Contract]:
    if not DATA_FILE.exists():
        return []

    raw = json.loads(
        DATA_FILE.read_text(encoding="utf-8")
    )

    return [Contract(**item) for item in raw]


def save(contracts: list[Contract]) -> None:
    DATA_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    data = [c.to_dict() for c in contracts]

    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )