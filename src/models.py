from dataclasses import dataclass, asdict
from datetime import date

@dataclass
class Contract:
    number: str
    counterparty: str
    sign_date: str
    due_date: str
    amount: float
    status: str = "active"

    def is_overdue(self, today: date) -> bool:
        return (
            self.status == "active"
            and date.fromisoformat(self.due_date) < today
        )

    def to_dict(self) -> dict:
        return asdict(self)