"""In-memory data. It resets when the server restarts."""

from datetime import datetime, timedelta, timezone
from itertools import count

_NAMES = [
    "Sofia Marin", "Liam Porter", "Aisha Rahman", "Noah Fischer", "Mei Tanaka",
    "Omar Siddiqui", "Clara Jensen", "Lucas Moreau", "Priya Nair", "Ethan Cole",
    "Zara Malik", "Hugo Lindqvist", "Grace Mbeki", "Mateo Alvarez", "Hana Kim",
    "Oliver Grant", "Leila Haddad", "Jonas Weber", "Fatima Noor", "Samuel Reid",
    "Ines Costa", "Adam Novak", "Ruth Bennett", "Yusuf Demir", "Daniel Okafor",
]

_FIRST_DAY = datetime(2026, 10, 1, 9, 0, tzinfo=timezone.utc)


def timestamp(value: datetime | None = None) -> str:
    return (value or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")


customers: dict[str, dict] = {
    f"cus_{1001 + i}": {
        "id": f"cus_{1001 + i}",
        "name": name,
        "email": f"{name.split()[0].lower()}@example.com",
        "created_at": timestamp(_FIRST_DAY + timedelta(days=i)),
    }
    for i, name in enumerate(_NAMES)
}
payments: dict[str, dict] = {}
refunds: dict[str, dict] = {}
disputes: dict[str, dict] = {
    "dis_9001": {
        "id": "dis_9001",
        "payment_id": "pay_4200",
        "amount": 12000,
        "currency": "USD",
        "reason": "product_not_received",
        "status": "needs_response",
        "respond_by": "2027-01-15T23:59:59Z",
    },
    "dis_9002": {
        "id": "dis_9002",
        "payment_id": "pay_4315",
        "amount": 3500,
        "currency": "GBP",
        "reason": "not_authorized",
        "status": "won",
        "respond_by": "2026-11-20T23:59:59Z",
    },
}

_counters = {"cus": count(1026), "pay": count(5001), "ref": count(7001)}


def new_id(prefix: str) -> str:
    return f"{prefix}_{next(_counters[prefix])}"
