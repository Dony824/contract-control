from datetime import date
from src.models import Contract


def test_overdue():
    c = Contract(
        "Д-002",
        "ИП Иванов",
        "2026-01-01",
        "2026-02-01",
        1000.0
    )

    assert c.is_overdue(date(2026, 3, 1)) is True
    assert c.is_overdue(date(2026, 1, 15)) is False


if __name__ == "__main__":
    test_overdue()
    print("OK")