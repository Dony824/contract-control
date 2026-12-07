from datetime import date
from src import service
from src.models import Contract


def main() -> None:
    service.add_contract(
        Contract(
            number="Д-001",
            counterparty="ООО Ромашка",
            sign_date="2026-01-10",
            due_date="2026-03-01",
            amount=150000.0
        )
    )

    service.refresh_overdue(date.today())

    print("Просроченные договоры:")

    for c in service.list_by_status("overdue"):
        print(
            f"{c.number} — {c.counterparty} "
            f"(до {c.due_date})"
        )


if __name__ == "__main__":
    main()