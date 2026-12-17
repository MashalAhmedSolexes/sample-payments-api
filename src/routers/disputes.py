"""Disputes: a customer asks their bank to reverse a payment."""

from typing import Literal, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from .. import store
from ..errors import ApiError

router = APIRouter()


class DisputeResponse(BaseModel):
    action: Literal["accept", "challenge"]
    explanation: Optional[str] = Field(default=None, max_length=2000)


@router.get("/v1/disputes")
def list_disputes(status: Optional[Literal["needs_response", "under_review", "won", "lost"]] = None):
    """List disputes. Use status to show only one kind, such as needs_response."""
    found = [d for d in store.disputes.values() if status is None or d["status"] == status]
    return {"data": found}


@router.post("/v1/disputes/{dispute_id}/respond")
def respond_to_dispute(dispute_id: str, body: DisputeResponse):
    """Accept a dispute, which returns the money, or challenge it with an explanation."""
    dispute = store.disputes.get(dispute_id)
    if dispute is None:
        raise ApiError(404, "dispute_not_found", "No dispute exists with this ID.")
    if dispute["status"] != "needs_response":
        raise ApiError(409, "dispute_closed", "This dispute no longer needs a response.")
    if body.action == "challenge" and not body.explanation:
        raise ApiError(400, "invalid_request", "explanation: Required when you challenge a dispute.")
    dispute["status"] = "lost" if body.action == "accept" else "under_review"
    return dispute
