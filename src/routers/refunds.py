"""Refund payments."""

from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from .. import store
from ..errors import ApiError
from .payments import display_amount, find_payment

router = APIRouter()


class RefundRequest(BaseModel):
    payment_id: str
    amount: Optional[int] = Field(default=None, gt=0)
    reason: Optional[str] = None


@router.post("/v1/refunds", status_code=201)
def create_refund(body: RefundRequest):
    """Refund a payment."""
    payment = find_payment(body.payment_id)
    already_refunded = sum(r["amount"] for r in store.refunds.values() if r["payment_id"] == payment["id"])
    remaining = payment["amount"] - already_refunded
    amount = body.amount or remaining
    if remaining == 0 or amount > remaining:
        raise ApiError(400, "refund_not_allowed", "The refund is more than the amount left on this payment.")

    refund = {
        "id": store.new_id("ref"),
        "payment_id": payment["id"],
        "amount": amount,
        "display_amount": display_amount(amount, payment["currency"]),
        "currency": payment["currency"],
        "reason": body.reason,
        "status": "succeeded",
        "created_at": store.timestamp(),
    }
    store.refunds[refund["id"]] = refund
    payment["status"] = "refunded" if amount == remaining else "partially_refunded"
    return refund


@router.get("/v1/refunds/{refund_id}")
def get_refund(refund_id: str):
    """Look up a refund."""
    refund = store.refunds.get(refund_id)
    if refund is None:
        raise ApiError(404, "refund_not_found", "No refund exists with this ID.")
    return refund
