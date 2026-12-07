from datetime import date
from src import storage
from src.models import Contract


def add_contract(c: Contract) -> None:
    contracts = storage.load()
    contracts.append(c)
    storage.save(contracts)


def refresh_overdue(today: date | None = None) -> int:
    today = today or date.today()

    contracts = storage.load()
    changed = 0

    for c in contracts:
        if c.is_overdue(today):
            c.status = "overdue"
            changed += 1

    storage.save(contracts)
    return changed


def list_by_status(status: str) -> list[Contract]:
    return [
        c for c in storage.load()
        if c.status == status
    ]