"""Take and look up payments."""

from typing import Literal, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from .. import store
from ..errors import ApiError

router = APIRouter()

_SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£"}


class PaymentRequest(BaseModel):
    amount: int = Field(gt=0)
    currency: Literal["USD", "EUR", "GBP"]
    customer_id: Optional[str] = None
    description: Optional[str] = None


def display_amount(amount: int, currency: str) -> str:
    """Amounts are whole numbers in the smallest unit: 5000 is $50.00."""
    return f"{_SYMBOLS[currency]}{amount // 100:,}.{amount % 100:02d}"


def find_payment(payment_id: str) -> dict:
    payment = store.payments.get(payment_id)
    if payment is None:
        raise ApiError(404, "payment_not_found", "No payment exists with this ID.")
    return payment


@router.post("/v1/payments", status_code=201)
def create_payment(body: PaymentRequest):
    """Take a payment."""
    if body.customer_id and body.customer_id not in store.customers:
        raise ApiError(404, "customer_not_found", "No customer exists with this ID.")
    payment = {
        "id": store.new_id("pay"),
        "amount": body.amount,
        "display_amount": display_amount(body.amount, body.currency),
        "currency": body.currency,
        "status": "succeeded",
        "customer_id": body.customer_id,
        "description": body.description,
        "created_at": store.timestamp(),
    }
    store.payments[payment["id"]] = payment
    return payment


@router.get("/v1/payments/{payment_id}")
def get_payment(payment_id: str):
    """Look up a payment."""
    return find_payment(payment_id)

